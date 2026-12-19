"""Download UCI Online Retail II dataset."""
import urllib.request
import zipfile
from pathlib import Path

ZIP_URL = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
PAGE_URL = "https://archive.ics.uci.edu/dataset/502/online+retail+ii"
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)
ZIP_PATH = RAW_DIR / "online_retail_ii.zip"
XLSX_PATH = RAW_DIR / "online_retail_II.xlsx"

if XLSX_PATH.exists():
    print(f"Already have {XLSX_PATH}, skipping download.")
else:
    print(f"Downloading {ZIP_URL} ... (may take 30 sec to several minutes, please wait)")
    try:
        urllib.request.urlretrieve(ZIP_URL, ZIP_PATH)
        print(f"Downloaded {ZIP_PATH} ({ZIP_PATH.stat().st_size / 1_000_000:.1f} MB)")
        if zipfile.is_zipfile(ZIP_PATH):
            with zipfile.ZipFile(ZIP_PATH) as z:
                print("Files in ZIP:", z.namelist())
                z.extractall(RAW_DIR)
            print(f"Unzipped to {RAW_DIR}")
        else:
            # If it arrived as .xlsx directly, save it as .xlsx
            ZIP_PATH.rename(XLSX_PATH)
            print(f"Saved directly as {XLSX_PATH}")
    except Exception as e:
        print(f"Direct ZIP failed: {e}")
        print(f"Fallback: download manually from {PAGE_URL}")
        print("Save it as data/raw/online_retail_II.xlsx")
        raise
    # If extracted file has a slightly different name, normalise it
    if not XLSX_PATH.exists():
        candidates = list(RAW_DIR.glob("*.xlsx"))
        print("Found xlsx files:", candidates)
        if candidates:
            candidates[0].rename(XLSX_PATH)
            print(f"Renamed {candidates[0]} -> {XLSX_PATH}")

print("Done. Check:", XLSX_PATH.exists())
