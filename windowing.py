"""Lesson 2 exercise: build supervised windows and prove no input window
overlaps its target window.

Contract exercised here (formalised in lesson 5):
    input  = 168 consecutive hourly values (one week of history)
    target = the next 24 hourly values, starting at midnight

Every input window must END BEFORE its target window BEGINS.
Run: python3 windowing.py
"""

import math

HOURS_PER_DAY = 24
INPUT_LEN = 168   # 7 days of history
OUTPUT_LEN = 24   # next-day forecast


def make_series(weeks: int = 2) -> list[float]:
    """Same hand-calculable series as main.py: demand(t) = 100 + 20 cos(2 pi (t mod 24) / 24)."""
    return [100 + 20 * math.cos(2 * math.pi * (h % HOURS_PER_DAY) / HOURS_PER_DAY)
            for h in range(weeks * HOURS_PER_DAY * 7)]


def make_windows(series, input_len=INPUT_LEN, output_len=OUTPUT_LEN,
                 step=HOURS_PER_DAY, midnight_only=True):
    """Yield (inputs, targets, input_start, target_start) windows.

    inputs  = series[s : s + input_len]
    targets = series[s + input_len : s + input_len + output_len]

    The target always begins exactly where the input ends: no gap, no overlap.
    With step=24 and input_len a multiple of 24, every window starts at the
    same hour of day; midnight_only then keeps only targets starting at 00:00.
    """
    windows = []
    s = 0
    while s + input_len + output_len <= len(series):
        target_start = s + input_len
        if not midnight_only or target_start % HOURS_PER_DAY == 0:
            windows.append((
                series[s:target_start],
                series[target_start:target_start + output_len],
                s,
                target_start,
            ))
        s += step
    return windows


def check_windowing(windows, series) -> list[str]:
    """Assert the no-leakage property on every window; return failure messages."""
    failures = []
    for i, (inputs, targets, s, target_start) in enumerate(windows):
        last_input_idx = s + INPUT_LEN - 1
        first_target_idx = target_start
        if not (last_input_idx < first_target_idx):
            failures.append(f"window {i}: input index {last_input_idx} not before target index {first_target_idx}")
        if inputs != series[s:s + INPUT_LEN]:
            failures.append(f"window {i}: inputs do not match series[{s}:{s + INPUT_LEN}]")
        if targets != series[target_start:target_start + OUTPUT_LEN]:
            failures.append(f"window {i}: targets do not match series[{target_start}:{target_start + OUTPUT_LEN}]")
        if len(inputs) != INPUT_LEN or len(targets) != OUTPUT_LEN:
            failures.append(f"window {i}: bad lengths {len(inputs)}/{len(targets)}")
    return failures


def hand_check(windows, series):
    """Values computable on paper, used to prove the code is correct."""
    # Hour 0 of the repeating pattern: cos(0) = 1 -> 120 kW.
    assert abs(series[0] - 120) < 1e-9, series[0]
    # Hour 6: cos(pi/2) = 0 -> 100 kW.
    assert abs(series[6] - 100) < 1e-9, series[6]

    inputs, targets, s, target_start = windows[0]
    # First window: input = hours 0..167, target = hours 168..191 (day 7, 00:00).
    assert (s, target_start) == (0, 168)
    # Target hour 0 repeats hour 0 one week earlier: both are 120 kW.
    assert abs(targets[0] - series[0]) < 1e-9
    # Last input hour is 167 -> hour-of-day 23 -> cos(2 pi * 23/24) ~ 0.9659.
    expected_last = 100 + 20 * math.cos(2 * math.pi * 23 / 24)
    assert abs(inputs[-1] - expected_last) < 1e-9
    # The target day equals the input's last day shifted by one week (same weekday).
    assert targets == inputs[-24:]


def main():
    series = make_series(weeks=2)  # 336 hourly values
    windows = make_windows(series)

    print(f"Series length: {len(series)} hours")
    print(f"Windows: {len(windows)} (input={INPUT_LEN}h, target={OUTPUT_LEN}h from midnight)\n")

    for i, (inputs, targets, s, t) in enumerate(windows):
        print(f"window {i}: input hours {s:>3}..{s + INPUT_LEN - 1:<3} "
              f"-> target hours {t:>3}..{t + OUTPUT_LEN - 1:<3} "
              f"(target[0] hour-of-day {t % 24})")

    failures = check_windowing(windows, series)
    hand_check(windows, series)

    if failures:
        print("\nLEAKAGE / MISMATCH FOUND:")
        for f in failures:
            print(" -", f)
        raise SystemExit(1)

    print("\nAll checks passed: every input window ends before its target window begins;")
    print("targets match the series exactly and hand-computed values are correct.")


if __name__ == "__main__":
    main()
