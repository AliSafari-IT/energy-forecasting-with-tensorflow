"""Two weeks of hourly demand with an exact, repeating daily pattern."""

import os
import argparse
from pathlib import Path
import datetime

import IPython
import IPython.display
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import tensorflow as tf

mpl.rcParams['figure.figsize'] = (8, 6)
mpl.rcParams['axes.grid'] = False

hours = np.arange(24 * 14)
# Demand in kW: y(t) = 100 + 20 cos(2 pi t / 24).
# Modulo 24 ensures the same hourly values repeat on every day.
daily_pattern = 100 + 20 * np.cos(2 * np.pi * (hours % 24) / 24)
series = daily_pattern.copy()  # No noise, trend, or rounding of the data.


if __name__ == "__main__":
    print("Hour    Expected demand (kW)")
    for hour in range(25):
        print(f"{hour:4d}    {series[hour]:.2f}")

    # A seasonal naive forecast: tomorrow repeats today's 24 hourly values.
    tomorrow_forecast = series[-24:].copy()
    print("\nTomorrow's forecast (kW):")
    print(np.round(tomorrow_forecast, 1))

def plot_climate():
    """Download and plot hourly temperature, pressure, and air density."""
    zip_path = tf.keras.utils.get_file(
        origin='https://storage.googleapis.com/tensorflow/tf-keras-datasets/jena_climate_2009_2016.csv.zip',
        fname='jena_climate_2009_2016.csv.zip',
        extract=True)
    csv_path, _ = os.path.splitext(zip_path)
    extracted_path = Path(zip_path)
    # Recent Keras versions return the extraction directory.
    if extracted_path.is_dir():
        csv_path = next(extracted_path.rglob('jena_climate_2009_2016.csv'))
    else:
        csv_path = Path(csv_path)

    df = pd.read_csv(csv_path).iloc[5::6].copy()
    date_time = pd.to_datetime(df.pop('Date Time'), format='%d.%m.%Y %H:%M:%S')
    plot_features = df[['T (degC)', 'p (mbar)', 'rho (g/m**3)']].copy()
    plot_features.index = date_time
    print(df.describe().transpose())
    for data, filename, title in (
        (plot_features, 'climate_full.png', 'Jena climate — full dataset'),
        (plot_features.iloc[:480], 'climate_480_hours.png', 'Jena climate — first 480 hours'),
    ):
        axes = data.plot(subplots=True, figsize=(10, 8))
        figure = axes[0].figure
        figure.suptitle(title)
        figure.tight_layout(rect=(0, 0, 1, 0.96))
        output = Path(__file__).with_name(filename)
        figure.savefig(output)
        print(f"Climate plot saved to {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--climate', action=argparse.BooleanOptionalAction, default=True,
                        help='Download and plot the Jena climate dataset (default: enabled)')
    args = parser.parse_args()

    fig, ax = plt.subplots()
    ax.plot(hours, series)
    ax.set(xlabel="Hour", ylabel="Demand (kW)",
           title="Repeating daily energy demand by TensorFlow")
    fig.tight_layout()
    output_path = Path(__file__).with_name('daily_demand.png')
    fig.savefig(output_path)
    print(f"\nPlot saved to {output_path}")

    if args.climate:
        try:
            plot_climate()
        except Exception as exc:
            print(f"Climate plots unavailable: {exc}")
            print("The demand plot is still available. Retry with internet access.")

    plt.show()
