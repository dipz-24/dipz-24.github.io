"""Clean UCI Online Retail II -> data/processed/sales_clean.csv + cancellations/returns table.

Handles BOTH column naming variants:
- Normalised: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country
- Raw UCI: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country
Treats printed columns as authoritative — maps them to snake_case canonical names.
"""
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw" / "online_retail_II.xlsx"
OUT_DIR = BASE / "data" / "processed"
OUT_DIR.mkdir(parents=True, exist_ok=True)

COLUMN_MAP = {
    "invoice": "invoice_no",
    "invoiceno": "invoice_no",
    "stockcode": "stock_code",
    "description": "description",
    "quantity": "quantity",
    "invoicedate": "invoice_date",
    "price": "unit_price",
    "unitprice": "unit_price",
    "customer id": "customer_id",
    "customerid": "customer_id",
    "country": "country",
}

def normalise_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    rename = {}
    for c in df.columns:
        key = c.strip().lower().replace("_", "").replace(" ", "")
        # need to keep "customer id" mapping: use lower with space removed
        # Build lookup with spaces removed
        for raw, canon in COLUMN_MAP.items():
            if raw.replace(" ", "") == key:
                rename[c] = canon
                break
    df = df.rename(columns=rename)
    return df

def main():
    print(f"Loading {RAW}")
    xls = pd.read_excel(RAW, sheet_name=None, engine="openpyxl")
    frames = []
    for name, df in xls.items():
        print(f"Sheet {name!r}: shape {df.shape}, columns {list(df.columns)}")
        df = normalise_columns(df)
        df["sheet_year"] = name
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    rows_in = len(df)
    print(f"Total rows in: {rows_in}")

    # Parse dates
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
    bad_dates = df["invoice_date"].isna().sum()
    df = df.dropna(subset=["invoice_date"])
    print(f"Dropped {bad_dates} rows with unparseable invoice_date")

    # Ensure types
    df["invoice_no"] = df["invoice_no"].astype(str)
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    # Flags — do not silently delete
    df["is_cancellation"] = df["invoice_no"].str.startswith("C").astype(int)
    df["is_return"] = (df["quantity"] < 0).astype(int)
    df["is_missing_customer"] = df["customer_id"].isna().astype(int)

    # Revenue
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["invoice_date_only"] = df["invoice_date"].dt.date
    df["year_month"] = df["invoice_date"].dt.strftime("%Y-%m")

    # Cleaning log
    total = len(df)
    n_canc = int(df["is_cancellation"].sum())
    n_ret = int(df["is_return"].sum())
    n_missing = int(df["is_missing_customer"].sum())
    print("\n=== CLEANING LOG ===")
    print(f"Rows in (all sheets): {rows_in}")
    print(f"Rows after date parse: {total}")
    print(f"Cancelled rows (InvoiceNo starts with C): {n_canc} ({n_canc/total*100:.2f}%)")
    print(f"Return rows (Quantity < 0): {n_ret} ({n_ret/total*100:.2f}%)")
    print(f"Missing CustomerID: {n_missing} ({n_missing/total*100:.2f}%)")

    # Save full table (with flags) for audit
    df.to_csv(OUT_DIR / "sales_all.csv", index=False)
    print(f"Saved {OUT_DIR / 'sales_all.csv'} ({len(df)} rows)")

    # Analysis table: exclude cancellations + returns + unit_price <= 0 + quantity <= 0
    analysis = df[(df["is_cancellation"] == 0) & (df["is_return"] == 0) & (df["unit_price"] > 0) & (df["quantity"] > 0)].copy()
    analysis.to_csv(OUT_DIR / "sales_clean.csv", index=False)
    print(f"Saved {OUT_DIR / 'sales_clean.csv'} ({len(analysis)} rows)")

    # Cancellations / returns table for loss story
    loss = df[(df["is_cancellation"] == 1) | (df["is_return"] == 1)].copy()
    loss.to_csv(OUT_DIR / "cancellations_returns.csv", index=False)
    print(f"Saved {OUT_DIR / 'cancellations_returns.csv'} ({len(loss)} rows)")
    print("\nDone. Next: load sales_clean.csv into DuckDB/SQLite and run sql/ queries.")

if __name__ == "__main__":
    main()
