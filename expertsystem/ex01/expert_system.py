"""
expert_system.py
----------------
A tiny expert system: the air conditioning of a house.

It reads the OUTSIDE temperature from standard input (one number per
line), decides whether to heat, cool or do nothing, and prints:

    outside temperature - action - indoor temperature

Knowledge base (the rules):
    1. IF indoor < LOW           THEN start heating
    2. IF indoor > HIGH          THEN start cooling
    3. IF heating AND indoor >= target (middle of the comfort zone) THEN stop
    4. IF cooling AND indoor <= target                              THEN stop
    5. IF nothing is on          THEN the indoor temperature drifts
                                      slowly toward the outside one

The system is a state machine: it is in ONE state (heating, cooling or
nothing) and only changes state when a new input arrives.

Usage:
    python ../ex00/environment.py spring | python expert_system.py 13 15
"""

import argparse
import os
import sys


# ============================================================
# State names
# ============================================================

HEATING = "heating"
COOLING = "cooling"
NOTHING = "nothing"


# ============================================================
# The expert system
# ============================================================

class AirConditioner:
    """Inference engine + state of the house."""

    def __init__(self, low, high, ramp, max_power, drift):
        self.low = low
        self.high = high
        self.target = (low + high) / 2      # where heating/cooling stops
        self.ramp = ramp                    # power added per consecutive slice
        self.max_power = max_power
        self.drift = drift                  # slice movement toward outside
        self.state = NOTHING
        self.streak = 0                     # consecutive slices with the AC on
        self.indoor = None

    def decide(self) -> str:
        """Apply the rules to the current indoor temperature."""
        if self.state == HEATING and self.indoor < self.target:
            return HEATING                  # keep heating until the target
        if self.state == COOLING and self.indoor > self.target:
            return COOLING                  # keep cooling until the target
        if self.indoor < self.low:
            return HEATING
        if self.indoor > self.high:
            return COOLING
        return NOTHING

    def step(self, outside: float) -> tuple:
        """Handle one new input. Return (action, indoor temperature)."""
        if self.indoor is None:
            self.indoor = outside           # at the beginning: same as outside

        action = self.decide()

        # The longer the AC runs, the more power it delivers (up to a limit).
        if action != NOTHING and action == self.state:
            self.streak += 1
        elif action != NOTHING:
            self.streak = 1
        else:
            self.streak = 0
        self.state = action

        power = min(self.ramp * self.streak, self.max_power)
        if action == HEATING:
            self.indoor += power
        elif action == COOLING:
            self.indoor -= power
        else:
            gap = outside - self.indoor     # drift toward the outside
            self.indoor += max(-self.drift, min(self.drift, gap))

        return action, self.indoor


# ============================================================
# Run
# ============================================================

def parse_args():
    parser = argparse.ArgumentParser(
        description="Expert system: keeps the indoor temperature in a comfort zone."
    )
    parser.add_argument("low", type=float,
                        help="heating threshold: heat when indoor < low")
    parser.add_argument("high", type=float,
                        help="cooling threshold: cool when indoor > high")
    parser.add_argument("--ramp", type=float, default=0.25,
                        help="power added for each consecutive slice (default 0.25)")
    parser.add_argument("--max-power", type=float, default=1.0,
                        help="maximum degrees per slice (default 1.0)")
    parser.add_argument("--drift", type=float, default=0.25,
                        help="degrees per slice toward outside when idle (default 0.25)")
    args = parser.parse_args()

    if args.low >= args.high:
        parser.error("low must be smaller than high")
    if min(args.ramp, args.max_power, args.drift) < 0:
        parser.error("--ramp, --max-power and --drift must be 0 or more")
    return args


def main() -> None:
    args = parse_args()
    system = AirConditioner(args.low, args.high, args.ramp, args.max_power, args.drift)

    try:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                outside = float(line)
            except ValueError:
                print(f"[WARNING] ignored invalid input: {line!r}", file=sys.stderr)
                continue

            action, indoor = system.step(outside)
            print(f"{round(outside, 2)} - {action} - {round(indoor, 2)}", flush=True)
    except BrokenPipeError:
        # The program at the other end of the pipe (for example "head") stopped reading.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()