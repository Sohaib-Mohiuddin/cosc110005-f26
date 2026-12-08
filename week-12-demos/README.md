# Week 12: User interfaces continued

State, list displays, validation, reset actions, resizable layouts, and an integrated tracker.

Five core Python demos plus an optional extension for the professor to present in numerical order. Each file includes a problem, inputs and outputs, pseudocode, a desk check, and a try-it/discussion prompt.

## Run

From the repository root, using Python 3:

```bash
python3 week-12-demos/01_manage_counter_state.py
```

Replace the filename to run another demo. On Windows, `py` can be used in place of `python3`. No pip packages are required.

## Teaching sequence

| Demo | Focus |
| --- | --- |
| [01_manage_counter_state.py](01_manage_counter_state.py) | Maintain state between button events |
| [02_manage_a_listbox.py](02_manage_a_listbox.py) | Keep a list and its displayed contents synchronized |
| [03_validate_and_clear_a_form.py](03_validate_and_clear_a_form.py) | Support correction and reset in a form |
| [04_make_a_resizable_layout.py](04_make_a_resizable_layout.py) | Let widgets grow with their window |
| [05_build_a_score_tracker.py](05_build_a_score_tracker.py) | Combine list data, functions, and events |
| [06_schedule_a_countdown.py](06_schedule_a_countdown.py) | Optional extension: Schedule short callbacks without blocking the interface |

## Classroom flow

1. Read the problem and ask students to identify inputs, processing, and outputs.
2. Trace the pseudocode and predict the desk-check result before running.
3. Run the demo, then change one input or requirement at a time.
4. Use the try-it and discussion prompts to check understanding.

Hardcoded inputs are near the top of early demos or in the guarded demonstration block in later demos. Interactive scripts prompt in the terminal. Deliberate bugs are clearly labelled; restore any classroom edits before proceeding.

## GUI setup and verification

These demos require Tkinter and a graphical desktop. Check the local Python installation with `python3 -m tkinter`; it should open a test window. If Tkinter is missing, install the Tcl/Tk support appropriate to your Python installation (commonly `python3-tk` on Debian/Ubuntu). A headless terminal without a display cannot show these windows.

Run one demo at a time and close its window to finish. All data stays in memory. Use the desk check in each file as the manual verification script, then try invalid input, keyboard navigation, repeated actions, and resizing where relevant. Nothing is sent or saved by these demos.

Demo 5 imports [score_utils.py](score_utils.py); keep this companion beside the script. The pure functions are shared with the week 13 tests. Demo 6 is an optional extension introducing `after()`, cancellation, and `nonlocal`; discuss these before tracing its callbacks.
