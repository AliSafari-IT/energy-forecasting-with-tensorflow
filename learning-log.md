# Learning log

One entry per study session, following the lesson 2 template.

## 2026-12-16 — Lesson 2: Learning plan & windowing on a synthetic series

- **Time spent:** ~1 hour
- **Learning objective:** Understand the seven-stage plan; verify windowing code on a hand-calculable series before touching real data.
- **Exercise and code commit:** `windowing.py` — 168 h input / 24 h target windows (target starts at midnight) over the two-week synthetic demand series; automated no-overlap checks plus hand-computed assertions.
- **Explanation in my own words:** Each training sample is a slice of 168 consecutive hours followed immediately by the next 24 hours. The input's last index must be strictly before the target's first index — adjacent, never overlapping. On 336 hours this yields 7 forecast days (day 8 through day 14).
- **Mistake, diagnosis and correction:** Initial run environment had no Python packages (`python3.14` without pip/venv; `ensurepip` missing). Worked around it by writing the exercise in pure stdlib (`math`, no numpy) so it runs anywhere; numpy port comes after `python3.14-venv` is installed.
- **Test, chart or run evidence:** `python3 windowing.py` prints all 7 windows and passes every check; hand-checks confirm hour 0 = 120 kW, hour 6 = 100 kW, and window 0's target equals its last input day shifted one week.
- **Remaining question and next exercise:** Adjacent windows share input data (stride 24 < input 168), so train/validation/test splits must be chronological by target date — never random. Next: lesson 3, provenance of the UCI household dataset.

## 2026-12-16 — Lesson 3: Dataset provenance

- **Time spent:** ~45 min
- **Learning objective:** Download and audit the UCI household dataset; record citation, licence, checksums and quality counts.
- **Exercise and code commit:** `dataset_audit.py` + `data/PROVENANCE.md`; raw zip in git-ignored `data/raw/`.
- **Explanation in my own words:** The dataset is minute-level kW from ONE household in Sceaux, France (Dec 2006 – Nov 2010). Missing values are whole minutes (~1.25% of rows), not scattered cells. Every artifact must trace to the raw file via SHA-256, and the licence (CC BY 4.0) must be reviewed before anything derived is published.
- **Mistake, diagnosis and correction:** None blocking. Noted that `data/processed/` is git-ignored, so the provenance *record* lives at `data/PROVENANCE.md` (committed) while artifacts stay local.
- **Test, chart or run evidence:** Audit output: 2,075,259 rows, 2006-12-16 17:24 → 2010-11-26 21:02, 0 malformed/duplicate/unparseable, 25,979 rows fully missing; SHA-256 recorded in `data/PROVENANCE.md`.
- **Remaining question and next exercise:** How to handle the ~1.25% fully-missing minutes when aggregating to hourly kWh (lesson 4).

## 2026-12-16 — Lesson 4: Minute-to-hourly energy transformation

- **Time spent:** ~30 min
- **Learning objective:** Apply the 6-rule transformation contract to convert minute kW to hourly kWh.
- **Exercise and code commit:** `transform.py` + `data/processed/hourly_energy.csv` (34,589 hours, 34,085 complete, 504 incomplete).
- **Explanation in my own words:** Parse strictly (semicolon, dd/mm/yyyy), audit ordering/duplicates before aggregating, keep timezone-naive timestamps, convert via `sum(kW/60)` over 60 minutes, mark incomplete hours as missing. The key unit lesson: power (kW) is a rate, energy (kWh) is the amount over time.
- **Mistake, diagnosis and correction:** None. Initially considered forward-filling incomplete hours, but rule 5 says mark them missing instead — modelling choices like interpolation need separate evaluation.
- **Test, chart or run evidence:** Transform audit: 2,075,259 minutes → 34,589 hours; 34,085 complete (98.5%), 504 incomplete (1.5%); no duplicates or out-of-order timestamps. Hourly series saved.
- **Remaining question and next exercise:** How to define train/validation/test splits and exclude windows with missing input/target hours (lesson 5).

## 2026-12-16 — Lesson 5: Forecast contract and chronological splits

- **Time spent:** ~25 min
- **Learning objective:** Define the forecast contract (168h in, 24h out, midnight origin) and implement chronological splits with the containment rule.
- **Exercise and code commit:** `splits.py` + `data/processed/splits_summary.json` (467 train, 232 val, 210 test eligible origins).
- **Explanation in my own words:** Contract: 168 complete hourly inputs → 24 hourly kWh outputs, origin at midnight. Splits: train (→2009-01-01), val (2009), test (2010→). Containment rule: targets must stay inside their split; inputs may reach back. Exclude windows with any missing input/target hour. Normalisation stats come from training only.
- **Mistake, diagnosis and correction:** Initially set test end to dataset end, but the last origin needs room for 24 targets; adjusted to 2010-11-27 (dataset end + 1 day). First train origin is 2006-12-29 because we need 168h history before the first midnight.
- **Test, chart or run evidence:** Splits: 467 train, 232 val, 210 test eligible origins; total 909 forecast days. Dataset: 34,589 hours, 34,085 complete, 504 incomplete.
- **Remaining question and next exercise:** Build seasonal baselines (previous day, previous week) to compare against the neural network (lesson 6).
