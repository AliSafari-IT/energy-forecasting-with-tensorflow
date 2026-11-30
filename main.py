"""Two weeks of hourly demand with an exact, repeating daily pattern."""

import numpy as np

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
