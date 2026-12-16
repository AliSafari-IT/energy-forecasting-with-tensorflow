# Energy Forecasting with TensorFlow

My learning project for **Python, AI, and TensorFlow**, following [Energy Forecasting with TensorFlow: From Data to Deployment](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow) on ASafariM Knowledge.

The course builds a historical next-day household electricity forecaster: prepare data, establish seasonal baselines, train a small neural network, evaluate it without leaking future information, and plan a traceable deployment.

## Current project status

This repository currently contains exploratory examples in [`main.py`](main.py):

- Generate two weeks of hourly synthetic demand with an exactly repeating daily pattern.
- Forecast tomorrow by repeating the previous day's values.
- Plot demand and save `daily_demand.png`.
- Build 168-hour → 24-hour supervised windows on the synthetic series and verify no input/target overlap (`windowing.py`).
- Download the Jena climate dataset and plot hourly temperature, pressure, and air density for the full dataset and the first 480 hours.
- Save the climate plots as `climate_full.png` and `climate_480_hours.png`.

The synthetic demand follows:

```text
demand(t) = 100 + 20 × cos(2π × (t mod 24) / 24)  [kW]
```

At hours 0, 6, 12, 18, and 24, demand is 120, 100, 80, 100, and 120 kW. With no noise or trend, the previous-day forecast is exact.

**These are practice examples.** The course's forecasting dataset is the **UCI Individual Household Electric Power Consumption** dataset. The Jena climate exploration is separate. Model training, formal evaluation, and deployment have not yet been implemented here.

## Course lessons

The published course outline contains **14 lessons in six modules**, plus **21 study cards** and a **10-question assessment**. The summaries below describe the learning path, not completed repository features.

### Module 1 — Foundations

1. [Energy Forecasting with TensorFlow: Course Overview](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/5a6c556c-c561-4094-8ba9-165a4751d305) — Understand the historical forecasting task, its boundaries, and the criteria for success.
2. [Your Learning Plan: From Python Basics to a Deployed Model](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/64744e85-ecbe-4039-be89-2b7dedf33061) — Follow the seven-stage learning path, collect evidence of progress, and record each study session.

### Module 2 — Preparing the Data

3. [The Dataset: Household Power Consumption and Its Provenance](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/a46b3e57-eed3-4c03-953d-97f827f817aa) — Understand the UCI household dataset, its limitations, and how to track the source of derived artifacts.
4. [From Minute Power to Hourly Energy: The Transformation Contract](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/c4295e14-40a0-44a2-bab4-638e5fba4873) — Parse and audit minute readings, handle timestamps and incomplete hours, and convert power in kW into hourly energy in kWh.
5. [The Forecast Contract and Chronological Splits](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/cec281d7-bf3c-4a0b-ab80-5fcce98768c1) — Use 168 hours of history to predict 24 hours from midnight, with chronological training, validation, and test splits.

### Module 3 — Baselines

6. [Seasonal Baselines: Previous Day and Previous Week](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/9353c8ae-65f7-4772-b226-be3327891193) — Build daily and weekly seasonal predictors as reference points for judging the neural network.

### Module 4 — Building the TensorFlow Model

7. [Windowing Time Series and a 168-to-24 Dense Network in TensorFlow](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/1e0c8384-0198-4269-89fe-11e761408c8d) — Create supervised windows and build a small Keras dense network with 168 inputs and 24 outputs.
8. [Training Without Leakage: Scaling, Early Stopping and Reproducibility](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/44aa8565-a63e-4b16-9872-1e933889457f) — Fit scaling on training data, use validation for early stopping, restore the best checkpoint, and freeze the candidate before testing.

### Module 5 — Evaluation and Honest Reporting

9. [Evaluation Protocol: MAE, RMSE and Per-Horizon Errors](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/5e02c184-7a06-4a0b-92b0-687ebf55af9c) — Compare models on identical forecast days using overall, per-hour, and monthly errors, coverage, and relative improvement.
10. [Honest Results: Experiment Records and the Model Card](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/6aca27c3-18c4-427c-ae66-958ea8128ca4) — Record reproducible experiments and document intended uses, limitations, and results even when a baseline wins.

### Module 6 — Architecture and Deployment

11. [System Architecture: Separating Training from Serving](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/22e2a768-cc23-4586-8fdb-cb16621009b4) — Separate offline training from a private Python inference service and a TypeScript web application integrated with ASafariM OS.
12. [The Artifact Bundle and the Inference API Contract](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/d0afa07e-998a-4f24-a797-89030f0f7a33) — Package versioned artifacts, verify predictions survive saving and reloading, and define an API for forecasts, baselines, and actuals.
13. [Deploying the Forecaster: Release, Smoke Checks and Rollback](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/df43aa58-b489-4281-b764-03cdac113ba2) — Plan releases with immutable images, smoke checks, monitoring, and rollback to a known-good application and model pair.
14. [The Implementation Roadmap and What Comes Next](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/lessons/e1e020b1-da01-4f16-80e2-e1c919731ad4) — Work through five implementation milestones and their exit criteria, then consider extensions and unresolved decisions.

Review with the [study cards](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/cards) and [course assessment](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow/assessment).

## Run the examples

Use a Python environment that supports TensorFlow. From the repository directory on Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install ipython matplotlib numpy pandas seaborn tensorflow
python main.py
```

In PyCharm, select the project's `.venv` interpreter and run `main.py`.

The default run downloads the climate data if needed, prints summary statistics, saves PNG files beside the script, and opens Matplotlib figures. If the climate download fails, the script reports the error and still displays the demand plot.

To skip the climate download and run only the synthetic example:

```bash
python main.py --no-climate
```

For a terminal or server without a graphical display:

```bash
MPLBACKEND=Agg python main.py --no-climate
```

Open `daily_demand.png` to view the result. With the non-interactive `Agg` backend, `plt.show()` may warn that it cannot open a window; the PNG is still saved.

## Learning roadmap for this repository

- [x] Generate a predictable daily series and inspect its expected values.
- [x] Implement a previous-day forecast for the synthetic series.
- [x] Explore plotting and loading a public climate dataset.
- [x] Prepare and audit the course's UCI household electricity dataset (`dataset_audit.py`, provenance in `data/PROVENANCE.md`).
- [x] Convert minute-level power into hourly energy with explicit completeness rules (`transform.py`, hourly series in `data/processed/`).
- [x] Define chronological splits and 168-hour input / 24-hour target windows (windowing prototyped in `windowing.py`; splits implemented in `splits.py` with containment rule).
- [ ] Evaluate previous-day and previous-week baselines on the real dataset.
- [ ] Evaluate previous-day and previous-week baselines on the real dataset.
- [ ] Train a dense TensorFlow model without leakage.
- [ ] Compare predictions fairly and write an experiment record and model card.
- [ ] Package the model and verify save/reload prediction parity.
- [ ] Implement inference, the web interface, and release/rollback checks.

Course titles, ordering, and summaries are based on the [published course outline](https://learn.asafarim.site/courses/energy-forecasting-with-tensorflow), checked on November 30, 2026.
