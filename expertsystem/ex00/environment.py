"""
environment.py
--------------
Simulates the OUTSIDE temperature of a house for one full day.

A day is cut into 48 slices of 30 minutes. One slice is printed per
second, so a whole day takes about 48 seconds. The temperature depends
on the season, follows a daily sine curve (coldest at night, warmest in
the afternoon) and has small random variations.

Usage:
    python environment.py spring
    python environment.py 3 --delay 0      (no waiting, useful for tests)
"""

import argparse
import math
import os
import random
import sys
import time


# ============================================================
# Configuration
# ============================================================

SLICES_PER_DAY = 48                      # 24 h / 30 min
HOURS_PER_SLICE = 24 / SLICES_PER_DAY    # 0.5 h

# season -> (average temperature, daily amplitude) in degrees Celsius
SEASONS = {
    "spring": (12.0, 5.0),
    "summer": (25.0, 7.0),
    "autumn": (14.0, 4.0),
    "winter": (5.0, 4.0),
}

# The season can also be given as a number.
SEASON_NUMBERS = {"1": "spring", "2": "summer", "3": "autumn", "4": "winter"}
ALIASES = {"fall": "autumn"}


# ============================================================
# Helpers
# ============================================================

def parse_season(value: str):
    """Return the season name for a name or a number, or None if invalid."""
    value = value.strip().lower()
    value = ALIASES.get(value, value)
    if value in SEASONS:
        return value
    return SEASON_NUMBERS.get(value)


def base_temperature(hour: float, mean: float, amplitude: float) -> float:
    """Sine curve: coldest around 03:00, warmest around 15:00."""
    return mean + amplitude * math.cos(2 * math.pi * (hour - 15) / 24)


def simulate_day(season: str):
    """Yield the 48 outside temperatures of one day."""
    mean, amplitude = SEASONS[season]

    # Some days are a bit warmer or colder than the seasonal average.
    day_offset = random.uniform(-1.5, 1.5)

    noise = 0.0
    for i in range(SLICES_PER_DAY):
        hour = i * HOURS_PER_SLICE
        # Small random variation, linked to the previous one so that
        # the curve stays smooth instead of jumping around.
        noise = noise * 0.5 + random.uniform(-0.4, 0.4)
        yield round(base_temperature(hour, mean, amplitude) + day_offset + noise, 2)


# ============================================================
# Run
# ============================================================

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Simulate the outside temperature of one day."
    )
    parser.add_argument(
        "season",
        help="season name (spring, summer, autumn, winter) or number "
             "(1=spring, 2=summer, 3=autumn, 4=winter)",
    )
    parser.add_argument(
        "--delay", type=float, default=1.0,
        help="seconds to wait between two slices (default: 1.0)",
    )
    parser.add_argument(
        "--seed", type=int, default=None,
        help="optional random seed to repeat the same day",
    )
    args = parser.parse_args()

    season = parse_season(args.season)
    if season is None:
        parser.error(f"unknown season '{args.season}'")
    if args.delay < 0:
        parser.error("--delay must be 0 or more")
    if args.seed is not None:
        random.seed(args.seed)

    try:
        for i, temperature in enumerate(simulate_day(season)):
            # flush=True is essential: without it, the numbers wait in a
            # buffer when the output goes into a pipe (| expert_system.py).
            print(temperature, flush=True)
            if i < SLICES_PER_DAY - 1:
                time.sleep(args.delay)
    except BrokenPipeError:
        # The program at the other end of the pipe stopped reading.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()