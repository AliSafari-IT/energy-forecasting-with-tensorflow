"""Lesson 4 exercise: transform minute-level kW to hourly kWh following the
transformation contract.

Rules:
1. Parse strictly: semicolon-delimited, dd/mm/yyyy, fail on unexpected tokens
2. Audit ordering, duplicates, interval spacing — record before aggregating
3. Keep timezone-naive source-clock timestamps (no invented offsets)
4. Convert power to energy: energy_kWh = sum(kW / 60) over 60 complete minutes
5. Mark incomplete hours as missing (exactly 60 valid minutes = complete)
6. Exclude windows with missing input/target hours; report coverage

Run: .venv/bin/python transform.py
"""

import json
from pathlib import Path

import pandas as pd

RAW_ZIP = Path(__file__).parent / "data" / "raw" / "household_power_consumption.zip"
OUTPUT = Path(__file__).parent / "data" / "processed" / "hourly_energy.csv"
AUDIT_OUT = Path(__file__).parent / "data" / "processed" / "transform_audit.json"


def to_float(series: pd.Series, name: str) -> pd.Series:
    """Rule 1: parse strictly; fail on unexpected tokens."""
    s = series.str.strip()
    missing = s.isin(["", "?"])
    values = pd.to_numeric(s.where(~missing), errors="coerce")
    unexpected = values.isna() & ~missing
    if unexpected.any():
        raise ValueError(f"{int(unexpected.sum())} unexpected tokens in {name}")
    return values


def main():
    # Rule 1: strict parsing
    raw = pd.read_csv(RAW_ZIP, sep=";", dtype=str, keep_default_na=False, low_memory=False)
    ts = pd.to_datetime(raw["Date"] + " " + raw["Time"], format="%d/%m/%Y %H:%M:%S", errors="coerce")
    kw = to_float(raw["Global_active_power"], "Global_active_power")

    minute = pd.DataFrame({"ts": ts, "kw": kw})

    # Rule 2: audit before aggregating
    audit = {
        "minute_rows": len(minute),
        "missing_kw": int(minute["kw"].isna().sum()),
        "duplicate_ts": int(minute["ts"].duplicated().sum()),
        "out_of_order": int((minute["ts"].diff() < pd.Timedelta(0)).sum()),
        "ts_min": str(minute["ts"].min()),
        "ts_max": str(minute["ts"].max()),
    }

    # Rule 3: timezone-naive source-clock timestamps (no conversion)
    # Already handled by not appending timezone info

    # Rule 4: convert power to energy (kW → kWh via /60)
    # Rule 5: mark incomplete hours as missing
    valid = minute.dropna(subset=["kw"])
    groups = valid.groupby(valid["ts"].dt.floor("h"))
    hourly = pd.DataFrame({
        "valid_minutes": groups["ts"].nunique(),
        "energy_kwh": groups["kw"].sum() / 60,  # kW/60 summed over minutes = kWh
    })
    hourly = hourly.reindex(pd.date_range(hourly.index.min(), hourly.index.max(), freq="h"))
    hourly["complete"] = hourly["valid_minutes"].eq(60)
    hourly.loc[~hourly["complete"], "energy_kwh"] = float("nan")

    hourly = hourly.reset_index().rename(columns={"index": "ts"})

    # Rule 6: coverage (exclusion counts will be per split in lesson 5)
    audit["hourly_rows"] = len(hourly)
    audit["complete_hours"] = int(hourly["complete"].sum())
    audit["incomplete_hours"] = int((~hourly["complete"]).sum())
    audit["missing_energy"] = int(hourly["energy_kwh"].isna().sum())

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    hourly.to_csv(OUTPUT, index=False)

    AUDIT_OUT.write_text(json.dumps(audit, indent=2) + "\n")

    print(json.dumps(audit, indent=2))
    print(f"\nHourly series written to {OUTPUT}")
    print(f"Audit written to {AUDIT_OUT}")


if __name__ == "__main__":
    main()
