"""Demo 3: Support correction and reset in a form."""

# PROBLEM
# Validate a practice score and provide a Clear action that resets feedback and focus.
#
# INPUTS: Score text representing a whole number from 0 to 100.
# OUTPUTS: Feedback or an accepted score.
#
# PLAN (PSEUDOCODE)
# 1. Convert and range-check in a reusable function.
# 2. Catch validation errors in the callback.
# 3. Reset the field, message, and focus on Clear.

import tkinter as tk
from tkinter import ttk


def parse_score(text):
    """Return an integer score from 0 to 100; otherwise raise ValueError."""
    try:
        score = int(text)
    except ValueError:
        raise ValueError("Enter a whole-number score.") from None
    if not 0 <= score <= 100:
        raise ValueError("Score must be from 0 to 100.")
    return score


def main():
    root = tk.Tk()
    root.title('Support correction and reset in a form')
    frame = ttk.Frame(root, padding=20)
    frame.grid(row=0, column=0, sticky="nsew")
    entered = tk.StringVar()
    feedback = tk.StringVar(value="Enter a score from 0 to 100.")

    def submit():
        try:
            score = parse_score(entered.get())
        except ValueError as error:
            feedback.set(str(error))
            entry.focus_set()
            return
        feedback.set(f"Accepted score: {score}")

    def clear():
        entered.set("")
        feedback.set("Enter a score from 0 to 100.")
        entry.focus_set()

    ttk.Label(frame, text="Practice score:").grid(row=0, column=0, sticky="w")
    entry = ttk.Entry(frame, textvariable=entered)
    entry.grid(row=1, column=0, columnspan=2, sticky="ew", pady=5)
    ttk.Button(frame, text="Submit", command=submit).grid(row=2, column=0)
    ttk.Button(frame, text="Clear", command=clear).grid(row=2, column=1)
    ttk.Label(frame, textvariable=feedback).grid(row=3, column=0, columnspan=2, pady=10)
    root.bind("<Return>", lambda event: submit())
    entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# abc gives a conversion message; 101 gives a range message; 80 is accepted; Clear resets.
#
# TRY IT: Correct an invalid score without clearing first; test 0 and 100.
# DISCUSS: Why does parse_score raise an error instead of changing a widget?
