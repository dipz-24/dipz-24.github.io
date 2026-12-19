# Retail sales analytics | How much do repeat buyers contribute?

Customers with at least two distinct purchase invoices accounted for **96.8% of gross sales linked to a customer ID**. Identified sales covered 84.9% of gross sales. I would test a second-purchase campaign and track whether more first-time buyers return within 90 days. This analysis counts all purchases by repeat buyers, including their first order.

## Sales overview

Across 40,077 purchase invoices, gross sales reached **£20.53M**. The UK accounted for **85.1%**. Average invoice value was £512.36. November sales rose from £1.47M in 2010 to £1.51M in 2011. December 2011 ends on the 9th, so full-month comparisons exclude it.

## Why the totals changed

The two annual sheets in [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) contain 1,067,371 lines. Simply stacking them gave £20.97M. I treated identical lines shared across sheets as overlapping records. DuckDB EXCEPT ALL removes one match at a time, retaining the higher occurrence count for each line across the two sheets. This assumption removes 22,523 lines while preserving repeated entries within a sheet.

Of the remaining 1,044,848 lines, 1,019,654 had positive prices and quantities and no cancellation prefix. Gross sales sum quantity times price for these lines before refunds. Negative quantities and cancellation codes overlap, so the two amounts in report 03 cannot be added. Customer analysis excludes missing IDs.

## Reproduce the results

Run from the repository root with Python 3.11 or later.

```sh
python3 -m pip install -r requirements.txt
python3 src/download_data.py
python3 src/clean_data.py
python3 src/report.py
```

The cleaning step creates intermediate CSVs with both sheets. The report step resolves overlap, runs all eight SQL files and exports aggregate results to results/. Use these final tables for reporting. Customer-level records stay local. The Power BI folder contains a proposed dashboard design.

## SQL case studies

| Business question | Method | Finding |
| --- | --- | --- |
| Which ten customers spent the most? | [Rank buyers](sql/06_top_customers.sql) by gross spend | The highest-ranked buyer spent £580,987.04 across 145 invoices. [Anonymous results](results/06.csv) |
| How fast did sales grow? | [Compare consecutive months](sql/07_monthly_growth.sql) with LAG | November 2011 rose 30.69% from October. Compare against the same month last year (+2.7%) before extrapolating. [Monthly results](results/07.csv) |
| How much did overlapping records affect sales? | [Match rows across sheets](sql/08_overlap.sql) with INTERSECT ALL | The matching lines contributed £438,852.65 in gross sales before reconciliation. [Audit](results/08.csv) |
