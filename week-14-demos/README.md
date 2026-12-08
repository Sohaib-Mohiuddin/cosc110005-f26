# Week 14: Review and final exam

Cumulative practice covering data, selection, iteration, lists, functions, testing, and interface separation.

Five standalone Python demos for the professor to present in numerical order. Each file includes a problem, inputs and outputs, pseudocode, a desk check, and a try-it/discussion prompt.

## Run

From the repository root, using Python 3:

```bash
python3 week-14-demos/01_review_data_and_selection.py
```

Replace the filename to run another demo. On Windows, `py` can be used in place of `python3`. No pip packages are required.

## Teaching sequence

| Demo | Focus |
| --- | --- |
| [01_review_data_and_selection.py](01_review_data_and_selection.py) | Review data conversion and boundary decisions |
| [02_review_iteration.py](02_review_iteration.py) | Review loop termination and accumulated results |
| [03_review_arrays_and_functions.py](03_review_arrays_and_functions.py) | Review list processing and function contracts |
| [04_review_testing_and_debugging.py](04_review_testing_and_debugging.py) | Use tests to distinguish a bug from a valid edge case |
| [05_integrate_a_study_tracker.py](05_integrate_a_study_tracker.py) | Review a complete menu-driven program |

## Classroom flow

1. Read the problem and ask students to identify inputs, processing, and outputs.
2. Trace the pseudocode and predict the desk-check result before running.
3. Run the demo, then change one input or requirement at a time.
4. Use the try-it and discussion prompts to check understanding.

Hardcoded inputs are near the top of early demos or in the guarded demonstration block in later demos. Interactive scripts prompt in the terminal. Deliberate bugs are clearly labelled; restore any classroom edits before proceeding.

These are review and practice materials, not an actual exam, an exam answer key, or an official grading policy. Hide the worked code initially and ask students to sketch their own algorithm and test cases.

For interface review, revisit the week 12 score tracker and the week 13 live user-testing exercise. Ask students to trace an entry from the widget through validation, list update, calculation, and refreshed feedback.
