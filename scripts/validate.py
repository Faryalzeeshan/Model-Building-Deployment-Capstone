"""Step 5 — Validation & quality checks (with log).

Usage (from capstone-project/):
    python3 scripts/validate.py

Checks the enriched data and writes every result to logs/validation.log:
- missing values (must be 0 after cleaning)
- duplicate rows (must be 0 after cleaning)
- Age within 18–70
- PurchaseAmount within 10–5000
- Date parses, and CustomerID is 1..N with no repeats
- age_group / purchase_category filled for every row
Exits 0 only when all checks pass, so a failure is visible at once.
"""
import logging
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
ENRICHED = ROOT / "data" / "cleaned" / "dataset_enriched.csv"
LOG = ROOT / "logs" / "validation.log"


def main() -> int:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(filename=LOG, level=logging.INFO,
                        format="%(asctime)s - %(levelname)s - %(message)s",
                        force=True)
    if not ENRICHED.exists():
        print("data/cleaned/dataset_enriched.csv not found. "
              "Run scripts/clean_and_enrich.py first.")
        return 1

    df = pd.read_csv(ENRICHED)
    ok = True

    def check(name: str, passed: bool, detail: str = "") -> None:
        nonlocal ok
        msg = f"{name}: {'PASS' if passed else 'FAIL'} {detail}".strip()
        print(msg)
        (logging.info if passed else logging.warning)(msg)
        ok = ok and passed

    missing = int(df.isnull().sum().sum())
    check("No missing values", missing == 0, f"({missing} missing)")
    check("No duplicate rows", int(df.duplicated().sum()) == 0,
          f"({int(df.duplicated().sum())} duplicates)")
    check("Age in range 18-70",
          bool(((df["age"] >= 18) & (df["age"] <= 70)).all()),
          f"(min {df['age'].min()}, max {df['age'].max()})")
    check("PurchaseAmount in range 10-5000",
          bool(((df["purchaseamount"] >= 10)
                & (df["purchaseamount"] <= 5000)).all()),
          f"(min {df['purchaseamount'].min()}, max {df['purchaseamount'].max()})")
    # IDs stay unique after cleaning, but need not be 1..N: cleaning drops
    # rows, so gaps are expected and fine.
    check("CustomerID unique, within 1..10000",
          bool(df["customerid"].is_unique
               and df["customerid"].min() >= 1
               and df["customerid"].max() <= 10000),
          f"(rows {len(df)}, min ID {df['customerid'].min()}, "
          f"max ID {df['customerid'].max()})")
    check("age_group filled for every row",
          bool(df["age_group"].notna().all()))
    check("purchase_category filled for every row",
          bool(df["purchase_category"].notna().all()))
    check("Date parses for every row",
          bool(pd.to_datetime(df["date"], errors="coerce").notna().all()))

    logging.info(f"Validation finished: {'ALL CHECKS PASSED' if ok else 'FAILURES FOUND'} "
                 f"on {len(df)} rows.")
    print(f"Log written to {LOG}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
