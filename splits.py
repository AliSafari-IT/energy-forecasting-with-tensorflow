"""Lesson 5 exercise: forecast contract and chronological splits.

Forecast contract:
- Input: 168 complete hourly observations (one week)
- Output: next 24 hourly energy values in kWh
- Origin: source-clock midnight
- Features: historical energy only

Chronological splits:
- Training: dataset start to 2009-01-01
- Validation: 2009-01-01 to 2010-01-01
- Test: 2010-01-01 to dataset end

Containment rule: every target window must lie entirely inside its split.
Inputs may reach back into earlier periods (that history was available).
Windows with any missing input or target hour are excluded.

Run: .venv/bin/python splits.py
"""

import json
from pathlib import Path

import pandas as pd

HOURLY_CSV = Path(__file__).parent / "data" / "processed" / "hourly_energy.csv"
SPLITS_OUT = Path(__file__).parent / "data" / "processed" / "splits_summary.json"

INPUT_LEN = 168  # one week
OUTPUT_LEN = 24  # next day

SPLITS = {
    "train": ("2006-12-16", "2009-01-01"),
    "val": ("2009-01-01", "2010-01-01"),
    "test": ("2010-01-01", "2010-11-27"),  # dataset end + 1 day for last full target
}


def eligible_origins(hourly: pd.DataFrame, start: str, end: str) -> list[pd.Timestamp]:
    """Midnight origins whose 24 targets lie in [start, end) and whose 168 inputs are complete."""
    origins = []
    start_ts = pd.Timestamp(start)
    end_ts = pd.Timestamp(end)

    for origin in pd.date_range(start, end, freq="D", inclusive="left"):
        target_end = origin + pd.Timedelta(hours=OUTPUT_LEN - 1)
        if target_end >= end_ts:
            continue  # targets would exceed split end

        inputs = hourly.loc[origin - pd.Timedelta(hours=INPUT_LEN): origin - pd.Timedelta(hours=1)]
        targets = hourly.loc[origin: origin + pd.Timedelta(hours=OUTPUT_LEN - 1)]

        if len(inputs) == INPUT_LEN and len(targets) == OUTPUT_LEN \
                and inputs["complete"].all() and targets["complete"].all():
            origins.append(origin)

    return origins


def main():
    hourly = pd.read_csv(HOURLY_CSV, parse_dates=["ts"])
    hourly = hourly.set_index("ts")

    summary = {}
    for split_name, (start, end) in SPLITS.items():
        origins = eligible_origins(hourly, start, end)
        summary[split_name] = {
            "start": start,
            "end": end,
            "eligible_origins": len(origins),
            "origin_dates": [str(o) for o in origins[:10]],  # first 10 for inspection
        }

    # Coverage: total possible vs eligible
    all_origins = []
    for split_name, (start, end) in SPLITS.items():
        possible = list(pd.date_range(start, end, freq="D", inclusive="left"))
        all_origins.extend([(split_name, str(o)) for o in possible])

    summary["dataset_bounds"] = {
        "first_ts": str(hourly.index.min()),
        "last_ts": str(hourly.index.max()),
        "total_hours": len(hourly),
        "complete_hours": int(hourly["complete"].sum()),
        "incomplete_hours": int((~hourly["complete"]).sum()),
    }

    SPLITS_OUT.parent.mkdir(parents=True, exist_ok=True)
    SPLITS_OUT.write_text(json.dumps(summary, indent=2) + "\n")

    print(json.dumps(summary, indent=2))
    print(f"\nSplits summary written to {SPLITS_OUT}")


if __name__ == "__main__":
    main()
