# Capstone Project — Model Building & Deployment

A full data pipeline built from 1,000 rows of synthetic customer data from
Mockaroo: ingestion, cleaning, enrichment, validation, loading, a data model,
automation with logs, a Power BI dashboard, and version control.

- **Course:** Data Science Certification, North American College of Information
  and Technology
- **Student:** Faryal Zeeshan
- **Marks:** 100 marks = 50% of the grade
- **Due:** Monday, November 30, 2026 — submit the GitHub repo link via Canvas
- **Data:** Mockaroo only (teacher's instruction). One download of 1,000 rows.
  Teacher said the dataset is 500–1,000 rows (Nov 30, 2026), not 10,000.

## Results
- **1,000 rows**, 0 missing values, 0 duplicates after cleaning
- Validation: **8/8 checks PASS** — see `logs/validation.log`
- Total purchases: **$2,504,009.01**, average **$2,504.01**
- Top country: China (183 customers), then Indonesia (103)
- Age groups: Senior 406, Young Adult 288, Adult 286, Teen 20
- Purchase categories: VIP 813, High 93, Medium 75, Low 19

## Status
- [x] Step 1 Mockaroo data — 1,000 rows in `data/raw/dataset.csv`
- [x] Steps 2–4 cleaning + enrichment (`scripts/clean_and_enrich.py`)
- [x] Step 5 validation (`scripts/validate.py`, log in `logs/validation.log`)
- [x] Step 6 final file (`data/cleaned/dataset_final.csv`)
- [x] Step 7 ERD (`diagrams/erd.svg`)
- [x] Steps 8–9 automation (`scripts/run_pipeline.py`, `logs/pipeline.log`)
- [x] Step 10 Power BI dashboard (`dashboards/CapstoneP2-Dashboard.pbix`)
- [x] Step 11 GitHub repo + Canvas link

## How to run it
1. Follow `MOCKAROO-SETUP.md` and save the file as `data/raw/dataset.csv`.
2. Run the whole pipeline (from this folder):
   `python3 scripts/run_pipeline.py`
   Or run each step on its own: `clean_and_enrich.py`, then `validate.py`.
   (`scripts/join_raw.py` is kept for the old 10-file route; it is not needed
   for the 1,000-row dataset.)
3. Check `logs/validation.log` and `logs/pipeline.log` — every step logs
   its status and runtime.

## Data schema
| Column | Type | Notes |
|---|---|---|
| CustomerID | integer | 1–1000, unique |
| Name | text | Full name from Mockaroo |
| Age | integer | 18–70 |
| PurchaseAmount | number, 2 decimals | 10–5000 |
| Country | text | Country from Mockaroo |
| Date | date | Purchase date, 2025-11-30 to 2026-11-29 |

Derived columns (Step 4, bins from the brief):
- `age_group`: Teen (0–18), Young Adult (19–35), Adult (36–50), Senior (51–100)
- `purchase_category`: Low (0–100), Medium (101–500), High (501–1000), VIP (1001–5000)

## Power BI dashboard
`dashboards/CapstoneP2-Dashboard.pbix` — Customer Purchase Dashboard, 1,000 customers:
Total Sales $2.50M, Total Customers 1K, Sales by Country (Top 10), Sales by
Age Group, Sales by Purchase Category (donut), Monthly Sales (line chart).

## Folder structure (from the brief)
```
capstone-project/
├── data/raw/        # Mockaroo dataset.csv (1,000 rows)
├── data/cleaned/    # storage, cleaned, enriched, final files
├── notebooks/
├── scripts/         # join_raw, clean_and_enrich, validate, run_pipeline
├── sql/             # schema.sql (SQLite option from the brief)
├── diagrams/        # ERD
├── dashboards/      # Power BI dashboard (.pbix + PDF export)
├── logs/            # validation.log, pipeline.log
└── README.md
```

## Honest notes
- The data is synthetic Mockaroo data, as the brief asks — it is not real
  customer data.
- No Azure was used in this capstone. (The earlier Azure ETL capstone is a
  separate project, submitted November 11, 2026.)
