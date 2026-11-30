"""Steps 8–9 — Orchestration + monitoring/logging.

Usage (from capstone-project/):
    python3 scripts/run_pipeline.py

Runs the whole pipeline in order (join -> clean/enrich -> validate ->
load final file), timing each step and writing the result to
logs/pipeline.log with status, runtime and any error. This is the script
a scheduled run calls — e.g. a daily cron entry:
    0 8 * * * python3 /path/to/capstone-project/scripts/run_pipeline.py
Step 6 (loading) is inside: the final file is
data/cleaned/dataset_final.csv, saved from the enriched data.
"""
import logging
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "logs" / "pipeline.log"

RAW_DATASET = ROOT / "data" / "raw" / "dataset.csv"
# Teacher said 500–1,000 rows (Nov 30, 2026): one Mockaroo file is the
# dataset, so join_raw (the old 10-file route) runs only when dataset.csv
# is missing and the 10 mockaroo files are present.
STEPS = [
    ("clean_and_enrich", ["python3", "scripts/clean_and_enrich.py"]),
    ("validate", ["python3", "scripts/validate.py"]),
]
if not RAW_DATASET.exists():
    STEPS.insert(0, ("join_raw", ["python3", "scripts/join_raw.py"]))


def main() -> int:
    logging.basicConfig(filename=LOG, level=logging.INFO,
                        format="%(asctime)s - %(levelname)s - %(message)s",
                        force=True)
    overall_start = time.time()
    logging.info("Pipeline started.")
    for name, cmd in STEPS:
        start = time.time()
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        runtime = time.time() - start
        if result.returncode != 0:
            logging.error(f"Step {name} FAILED after {runtime:.1f}s. "
                          f"Output: {result.stdout.strip()} "
                          f"Error: {result.stderr.strip()}")
            print(f"FAILED at {name} — see {LOG}")
            return 1
        logging.info(f"Step {name} succeeded in {runtime:.1f}s.")
        print(f"{name}: OK ({runtime:.1f}s)")

    # Step 6 — load the final file (CSV, brief Option A)
    enriched = ROOT / "data" / "cleaned" / "dataset_enriched.csv"
    final = ROOT / "data" / "cleaned" / "dataset_final.csv"
    df = pd.read_csv(enriched)
    df.to_csv(final, index=False)
    logging.info(f"Step 6 loading: wrote {final} with {len(df)} rows.")
    print(f"Final file: {final} ({len(df)} rows)")

    total = time.time() - overall_start
    logging.info(f"Pipeline finished successfully in {total:.1f}s.")
    print(f"Pipeline finished successfully in {total:.1f}s. Log: {LOG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
