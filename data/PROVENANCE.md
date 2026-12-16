# Data provenance — UCI Individual Household Electric Power Consumption

Every derived artifact traces back to the raw input described here.

| Provenance field | Value |
| --- | --- |
| Citation | Hébrail, G. & Bérard, A. (2006). *Individual Household Electric Power Consumption* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C58K54 |
| Exact download URL and date | https://archive.ics.uci.edu/static/public/235/individual+household+electric+power+consumption.zip — fetched 2026-12-16 |
| Licence URL and attribution review | CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/legalcode (confirmed on the dataset page 2026-12-16). Attribution: cite Hébrail & Bérard as above. Publication of derived demo data stays gated until this review is complete; first app release is behind authentication. |
| Raw archive SHA-256 | `9f84b46ade8a2d8e1286ec4b2b6c2987a45a755c59f263be3b3b3d10dfbda3ff` (`household_power_consumption.zip`, 19.7 MB) |
| Actual rows and timestamp range | 2,075,259 data rows; 2006-12-16 17:24:00 → 2010-11-26 21:02:00 (matches the documented ~4 years, Dec 2006 – Nov 2010) |
| Duplicate, malformed and missing counts | 0 malformed lines, 0 duplicate rows, 0 duplicate timestamps, 0 unparseable timestamps; 25,979 rows (~1.25%) have all measurement values missing (`?`), 181,853 missing cells total |
| Transformation commit and environment | `dataset_audit.py` at commit `a2864c0` (+ working tree); Python 3.14.4, pandas 3.1.2, numpy 2.5.5, `.venv` |
| Processed artifact SHA-256 | `data/processed/audit_summary.json` — hash recorded when first derived artifact is produced |

## What this dataset cannot prove

One historical household in Sceaux, France, one meter, 2006–2010. Results do
not generalise to other homes, countries, or industrial sites without new
evidence.

## Data layout

- `data/raw/` — immutable raw download (git-ignored, read-only)
- `data/processed/` — generated artifacts (git-ignored)
- `dataset_audit.py` — reproducible audit; rerun with `.venv/bin/python dataset_audit.py`
