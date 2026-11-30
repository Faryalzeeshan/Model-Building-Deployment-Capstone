"""Steps 2–4 — Storage, cleaning/transformation, enrichment.

Usage (from capstone-project/):
    python3 scripts/clean_and_enrich.py

Follows the teacher's brief exactly:
- Step 2 (Option A, beginner-friendly): store the raw data as CSV.
- Step 3: drop missing values, drop duplicates, lowercase column names,
  parse the date column -> data/cleaned/dataset_cleaned.csv
- Step 4: add age_group (Teen / Young Adult / Adult / Senior) and
  purchase_category (Low / Medium / High / VIP) with the brief's bins
  -> data/cleaned/dataset_enriched.csv
Prints row counts before/after so every step can be checked.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "dataset.csv"
CLEANED = ROOT / "data" / "cleaned"


def main() -> int:
    if not RAW.exists():
        print("data/raw/dataset.csv not found. Run scripts/join_raw.py first.")
        return 1
    CLEANED.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW)
    print(f"Raw rows: {len(df)}")

    # Step 2 — storage (CSV copy of the raw data, as in the brief)
    df.to_csv(CLEANED / "dataset_storage.csv", index=False)

    # Step 3 — cleaning, exactly as the brief
    rows_before = len(df)
    df = df.dropna()
    df = df.drop_duplicates()
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    df["date"] = pd.to_datetime(df["date"])
    print(f"Cleaning: {rows_before} -> {len(df)} rows "
          f"({rows_before - len(df)} removed as missing/duplicate)")
    df.to_csv(CLEANED / "dataset_cleaned.csv", index=False)

    # Step 4 — enrichment, bins exactly as the brief
    df["age_group"] = pd.cut(
        df["age"], bins=[0, 18, 35, 50, 100],
        labels=["Teen", "Young Adult", "Adult", "Senior"])
    df["purchase_category"] = pd.cut(
        df["purchaseamount"], bins=[0, 100, 500, 1000, 5000],
        labels=["Low", "Medium", "High", "VIP"])
    df.to_csv(CLEANED / "dataset_enriched.csv", index=False)
    print(f"Enriched rows: {len(df)}")
    print("Age groups:\n", df["age_group"].value_counts(dropna=False).to_string())
    print("Purchase categories:\n",
          df["purchase_category"].value_counts(dropna=False).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
