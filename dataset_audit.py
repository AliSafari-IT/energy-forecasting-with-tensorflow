"""Lesson 3 exercise: audit the raw UCI household power dataset.

Reads data/raw/household_power_consumption.zip (read-only), reports the
numbers the provenance record needs: row count, timestamp range, missing
values, duplicates and malformed lines.

Run: .venv/bin/python dataset_audit.py
"""

import json
from pathlib import Path

import pandas as pd

RAW_ZIP = Path(__file__).parent / "data" / "raw" / "household_power_consumption.zip"
OUT = Path(__file__).parent / "data" / "processed" / "audit_summary.json"

EXPECTED_COLUMNS = [
    "Date", "Time", "Global_active_power", "Global_reactive_power",
    "Voltage", "Global_intensity", "Sub_metering_1",
    "Sub_metering_2", "Sub_metering_3",
]


def main():
    # '?' marks missing values in this dataset; keep_bad_lines equivalent via python engine check.
    df = pd.read_csv(RAW_ZIP, sep=";", na_values="?", low_memory=False)

    n_lines_in_zip = sum(1 for _ in open(RAW_ZIP)) if RAW_ZIP.suffix != ".zip" else None

    # Malformed lines: pandas skips nothing silently here, so compare row count
    # against the physical line count inside the archive.
    import zipfile
    with zipfile.ZipFile(RAW_ZIP) as zf:
        name = zf.namelist()[0]
        with zf.open(name) as fh:
            physical_lines = sum(1 for _ in fh)
    header_and_rows = len(df) + 1  # +1 for the header line
    malformed = physical_lines - header_and_rows

    # Timestamps: Date and Time are separate fields (dd/mm/yyyy and HH:MM:SS).
    ts = pd.to_datetime(df["Date"] + " " + df["Time"], format="%d/%m/%Y %H:%M:%S",
                        errors="coerce")
    bad_timestamps = int(ts.isna().sum())

    dup_rows = int(df.duplicated().sum())
    dup_timestamps = int(ts.duplicated().sum())

    summary = {
        "rows_parsed": int(len(df)),
        "physical_lines_in_txt": physical_lines,
        "malformed_lines": malformed,
        "columns": list(df.columns),
        "columns_match_expected": list(df.columns) == EXPECTED_COLUMNS,
        "timestamp_min": str(ts.min()),
        "timestamp_max": str(ts.max()),
        "unparseable_timestamps": bad_timestamps,
        "duplicate_rows": dup_rows,
        "duplicate_timestamps": dup_timestamps,
        "missing_per_column": {c: int(df[c].isna().sum()) for c in df.columns},
        "missing_total": int(df.isna().sum().sum()),
        "global_active_power_unit": "kW (minute-averaged active power)",
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(summary, indent=2) + "\n")

    print(json.dumps(summary, indent=2))
    print(f"\nAudit written to {OUT}")


if __name__ == "__main__":
    main()
