"""Step 1 — Join the 10 Mockaroo files into one dataset.csv.

Usage (from capstone-project/):
    python3 scripts/join_raw.py

Reads data/raw/mockaroo-01.csv ... mockaroo-10.csv (1,000 rows each),
concatenates them, renumbers CustomerID 1..10000 (each file restarts at 1),
and writes data/raw/dataset.csv. Prints the row count for verification.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

EXPECTED_COLUMNS = ["CustomerID", "Name", "Age", "PurchaseAmount", "Country", "Date"]


def main() -> int:
    files = [RAW / f"mockaroo-{i:02d}.csv" for i in range(1, 11)]
    missing = [str(f) for f in files if not f.exists()]
    if missing:
        print("Missing files:")
        for f in missing:
            print("  -", f)
        print("Download all 10 files first (see MOCKAROO-SETUP.md).")
        return 1

    frames = []
    for f in files:
        df = pd.read_csv(f)
        if list(df.columns) != EXPECTED_COLUMNS:
            print(f"WARNING: {f.name} has columns {list(df.columns)}")
            print(f"Expected: {EXPECTED_COLUMNS}")
            return 1
        frames.append(df)

    combined = pd.concat(frames, ignore_index=True)
    combined["CustomerID"] = range(1, len(combined) + 1)

    out = RAW / "dataset.csv"
    combined.to_csv(out, index=False)
    print(f"Joined {len(files)} files -> {out}")
    print(f"Rows: {len(combined)} (expected 10000)")
    print(f"Columns: {list(combined.columns)}")
    print(combined.head(3).to_string(index=False))
    return 0 if len(combined) == 10000 else 1


if __name__ == "__main__":
    sys.exit(main())
