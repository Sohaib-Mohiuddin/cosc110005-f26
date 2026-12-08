# Ticket calculator UI test plan

Use this manual test plan to check [Demo 7](07_test_a_ticket_calculator.py) through its window. Work out the expected result from the rules before running each case. For example, three Student tickets should cost 3 × $5 = $15.

## What the calculator should do

- Accept a whole-number quantity from 1 through 6. It allows spaces around the number.
- Student tickets cost $5 each and General tickets cost $8 each. **Calculate** shows the total with two decimal places. Pressing Enter in the quantity field also calculates.
- Replace the result with a correction message for invalid input and return keyboard focus to the quantity field.
- **Reset** restores the empty quantity, the Student selection, the opening message, and focus in the quantity field.

## Run and record

Open a terminal in the repository root. On Windows, run the following command. On macOS or Linux, use `python3` in place of `py`.

```powershell
py week-11-demos/07_test_a_ticket_calculator.py
```

Record your operating system and Python version (`py --version` or `python3 --version`). Run UI-01 on a fresh launch. Before each later case, click **Reset** to get a consistent starting point. If Reset fails, record that in UI-11 and reopen the app between cases.

Write what you actually saw, including any message and the control that had keyboard focus when the case checks focus. Mark **Pass** if every expected result matches, **Fail** if something differs, or **Blocked** with the reason if you could run only part of the case or none of it.

## Test cases

| Case | Steps | Expected result | Actual result | Status |
| --- | --- | --- | --- | --- |
| UI-01 Start | Open the app. | **Campus Event Tickets** opens. The quantity is blank and ready for typing. **Student ($5.00)** is selected and **General ($8.00)** is available. The result reads `Enter a quantity to see the total.` | | |
| UI-02 Calculate twice | Type `3` and click **Calculate** twice. | The result reads `Total: $15.00` after each click, with one total displayed. | | |
| UI-03 Switch ticket type | Type `3`, click **Calculate**, then select **General** and click **Calculate** again. | The first total is `Total: $15.00`. After the second calculation, **General** is the only selected option, the quantity is `3`, and the result reads `Total: $24.00`. | | |
| UI-04 Blank quantity | Click **Calculate** with the field blank. Then type three spaces and try again. | On both attempts, the result reads `Enter a whole number.` and focus is in the quantity field. | | |
| UI-05 Invalid format | Type `2.5` and click **Calculate**. Replace it with `two` and repeat. | On both attempts, the result reads `Enter a whole number.` and focus is in the quantity field. | | |
| UI-06 Below minimum | Type `0` and click **Calculate**. | The result reads `Enter a quantity from 1 to 6.` and focus is in the quantity field. | | |
| UI-07 Minimum | Type `1` and click **Calculate**. | The result reads `Total: $5.00`. | | |
| UI-08 Maximum | Type `6` and click **Calculate**. | The result reads `Total: $30.00`. | | |
| UI-09 Above maximum | Type `7` and click **Calculate**. | The result reads `Enter a quantity from 1 to 6.` and focus is in the quantity field. | | |
| UI-10 Recover from an error | Select **General**, enter `2`, and calculate. Replace `2` with `7` and calculate. Replace `7` with `4` surrounded by one space on each side and calculate. | The result reads `Total: $16.00`, then `Enter a quantity from 1 to 6.`, then `Total: $32.00`. **General** is selected after all three attempts. | | |
| UI-11 Reset | Select **General**, enter `2`, click **Calculate**, then click **Reset**. | The quantity is blank and ready for typing, **Student** is selected, and the result reads `Enter a quantity to see the total.` | | |
| UI-12 Submit with Enter | Type `2` in the quantity field and press Enter. | The result reads `Total: $10.00`. | | |
| UI-13 Navigate with the keyboard | Type `3`. Press Tab twice to reach **General** and use Space to select it. Tab to **Calculate** and press Space. Press Tab, then Shift+Tab. | Focus moves through **Student**, **General**, **Calculate**, **Reset**, and back to **Calculate**. **General** is selected and the result reads `Total: $24.00`. | | |
| UI-14 Resize | Calculate the total for `1` Student ticket. Drag a window corner outward and then back to the starting size. | The labels, entry, choices, buttons, and `Total: $5.00` are fully visible at both sizes. | | |

For UI-02, a completed record could read “Both clicks showed `Total: $15.00` in a single result label. **Pass.**”

## Report and retest a defect

1. Make a copy of the Python file. In `calculate_total` in your copy, change `<= MAX_TICKETS` to `< MAX_TICKETS`. Launch the copy and run UI-08.
2. Write a defect report with a short title, your environment, the case ID, the exact steps, and the expected and actual results.
3. Restore `<= MAX_TICKETS` and run UI-08 again to check the fix. Rerun UI-02 to check that a typical calculation still works. Record both retest results.
