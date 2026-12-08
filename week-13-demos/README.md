# Week 13: Testing programs and user interfaces

Expected results, boundary tests, unittest, regression tests, and observed user workflows.

Five core Python demos plus an optional extension for the professor to present in numerical order. Each file includes a problem, inputs and outputs, pseudocode, a desk check, and a try-it/discussion prompt.

## Run

From the repository root, using Python 3:

```bash
python3 week-13-demos/01_run_table_driven_checks.py
```

Replace the filename to run another demo. On Windows, `py` can be used in place of `python3`. No pip packages are required.

## Teaching sequence

| Demo | Focus |
| --- | --- |
| [01_run_table_driven_checks.py](01_run_table_driven_checks.py) | Compare actual results with independent expectations |
| [02_check_validation_boundaries.py](02_check_validation_boundaries.py) | Test valid, invalid, and boundary inputs |
| [03_use_unittest.py](03_use_unittest.py) | Organize checks with the standard test framework |
| [04_capture_a_regression.py](04_capture_a_regression.py) | Keep a test for a previously discovered bug |
| [05_rehearse_a_user_acceptance_scenario.py](05_rehearse_a_user_acceptance_scenario.py) | Check a user workflow and state changes |
| [06_test_the_actual_tracker_rules.py](06_test_the_actual_tracker_rules.py) | Optional extension: Import and test the real interface calculation code |

## Classroom flow

1. Read the problem and ask students to identify inputs, processing, and outputs.
2. Trace the pseudocode and predict the desk-check result before running.
3. Run the demo, then change one input or requirement at a time.
4. Use the try-it and discussion prompts to check understanding.

Hardcoded inputs are near the top of early demos or in the guarded demonstration block in later demos. Interactive scripts prompt in the terminal. Deliberate bugs are clearly labelled; restore any classroom edits before proceeding.

## Run the testing demos

Execute each file directly. Demos 3, 4, and 6 use Python's built-in `unittest` framework and print named test results. Demos 1, 2, and 5 use small explicit checks. Run normally, without `-O`, because optimized Python disables `assert` statements. A failing check should produce a nonzero exit status.

Demos 1–5 repeat their small functions so they can be copied and run individually; they do not automatically verify the week 11/12 implementations. Demo 6 demonstrates the next step: importing the actual [week 12 helper module](../week-12-demos/score_utils.py) used by the GUI. Keep both week folders for this extension. It tests the real calculation and validation code, while visual layout and event wiring still need manual verification.

## Live user-testing exercise

Open `python3 week-12-demos/05_build_a_score_tracker.py`. Invite a volunteer to perform the following tasks without coaching. Use only invented scores. Explain that you are evaluating the interface, not the volunteer.

| Task | Expected behavior |
| --- | --- |
| Inspect the initial screen | Count 0; no average yet |
| Add 70 and 90 | Two scores; average 80.00 |
| Submit blank text, `oops`, -1, and 101 | Helpful feedback; existing scores and average unchanged |
| Correct the entry to 0 and submit | Three scores; average 53.33 |
| Activate Reset all | Empty list; count 0; no average; empty entry |
| Add 100 after reset | One score; average 100.00 |
| Repeat using Tab, Enter, and Space | Controls can be reached and activated using the keyboard |

Record the action, expected outcome, actual outcome, and any hesitation or confusing wording. Ask the volunteer to describe what they expect each control to do. Separate functional failures from usability observations, make one improvement, and repeat the affected task. For a defect report include the filename, exact steps and inputs, expected/actual behavior, and environment.

Use the [user-testing worksheet](../utilities/user_testing_worksheet.md) to record the live exercise.
