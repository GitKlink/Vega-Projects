"""Keep Microsoft Teams status active by simulating periodic user activity.

This script performs small mouse movements and light keypresses on a
configurable schedule so that Teams continues to detect the workstation as
in-use. It depends on the ``pyautogui`` package for the cross-platform input
automation.
"""

from __future__ import annotations

import argparse
import importlib.util
import time
from datetime import datetime, timedelta

if importlib.util.find_spec("pyautogui") is None:  # pragma: no cover - dependency check only
    raise SystemExit(
        "pyautogui is required for this script. Install it with 'pip install pyautogui'."
    )

import pyautogui


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Simulate light user activity (mouse wiggle + modifier key press) "
            "to keep Microsoft Teams status active."
        )
    )

    parser.add_argument(
        "--interval",
        type=float,
        default=60.0,
        help=(
            "Seconds to wait between activity pulses. The default is 60 seconds, "
            "which is frequent enough to avoid idle status without being "
            "disruptive."
        ),
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help=(
            "Total run time in minutes. If omitted, the script runs until "
            "interrupted with Ctrl+C."
        ),
    )
    parser.add_argument(
        "--distance",
        type=int,
        default=3,
        help=(
            "Pixels to wiggle the mouse in each direction. Using a tiny distance "
            "keeps the pointer from visibly wandering across the screen."
        ),
    )

    return parser.parse_args(argv)


def pulse(distance: int) -> None:
    """Perform a single micro-activity pulse.

    The mouse is nudged horizontally and then returned, followed by a Shift key
    tap. These operations are intentionally small to avoid interfering with
    foreground work.
    """

    original_pause = pyautogui.PAUSE
    pyautogui.PAUSE = 0  # keep each action tight so the pulse is quick
    try:
        pyautogui.moveRel(distance, 0, duration=0.1)
        pyautogui.moveRel(-distance, 0, duration=0.1)
        pyautogui.press("shift")
    finally:
        pyautogui.PAUSE = original_pause


def run_activity_loop(interval: float, duration_minutes: float | None, distance: int) -> None:
    end_time: datetime | None = None
    if duration_minutes is not None:
        end_time = datetime.now() + timedelta(minutes=duration_minutes)

    next_pulse = time.monotonic()
    try:
        while True:
            now = time.monotonic()
            if now >= next_pulse:
                pulse(distance)
                next_pulse = now + interval

            if end_time and datetime.now() >= end_time:
                print("Requested duration elapsed; exiting.")
                return

            time.sleep(0.25)
    except KeyboardInterrupt:
        print("Interrupted by user. Exiting.")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        run_activity_loop(args.interval, args.duration, args.distance)
    except pyautogui.FailSafeException:
        return "Mouse moved to a screen corner (fail-safe triggered)." and 1
    except Exception as exc:  # pragma: no cover - defensive user feedback
        return f"Error while simulating activity: {exc}" and 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
