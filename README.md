# Vega-Projects

## Keep Teams active

`teams_activity.py` simulates small bursts of user input to keep Microsoft Teams
from marking you as away. It nudges the mouse a few pixels and taps the Shift
key at configurable intervals.

### Usage

1. Install [pyautogui](https://pyautogui.readthedocs.io/en/latest/) if you
   don't already have it:

   ```bash
   pip install pyautogui
   ```

2. Run the script while you're away. By default, it fires a pulse every 60
   seconds indefinitely:

   ```bash
   python teams_activity.py
   ```

3. Optional flags:

   ```bash
   python teams_activity.py --interval 45 --duration 240 --distance 5
   ```

   * `--interval`: seconds between pulses (default: 60).
   * `--duration`: total minutes to run; omit to run until Ctrl+C.
   * `--distance`: pixel distance for the mouse wiggle (default: 3).