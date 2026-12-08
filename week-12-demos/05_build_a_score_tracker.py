"""Demo 5: Combine list data, functions, and events."""

# PROBLEM
# Track valid practice scores and display their average. Data lasts for one window session.
#
# INPUTS: Integer scores from 0 to 100 and Add or Reset actions.
# OUTPUTS: A score list, count, and average.
#
# PLAN (PSEUDOCODE)
# 1. Validate text before adding to the model list.
# 2. Rebuild the display from the list.
# 3. Reset the data and display together.

import tkinter as tk
from tkinter import ttk

# Keep this companion file beside the demo when copying it.
from score_utils import average_score, parse_score


def main():
    root = tk.Tk()
    root.title('Combine list data, functions, and events')
    frame = ttk.Frame(root, padding=20)
    frame.grid(row=0, column=0, sticky="nsew")
    scores = []
    entered = tk.StringVar()
    summary = tk.StringVar()
    feedback = tk.StringVar(value="Enter a score to begin.")

    def refresh():
        score_list.delete(0, tk.END)
        for score in scores:
            score_list.insert(tk.END, score)
        average = average_score(scores)
        if average is None:
            summary.set("Count: 0 | No average yet")
        else:
            summary.set(f"Count: {len(scores)} | Average: {average:.2f}")

    def add_score():
        try:
            score = parse_score(entered.get())
        except ValueError as error:
            feedback.set(str(error))
            return
        scores.append(score)
        entered.set("")
        refresh()
        feedback.set("Score added.")
        entry.focus_set()

    def reset():
        scores.clear()
        entered.set("")
        refresh()
        feedback.set("Tracker reset. Enter a score to begin.")
        entry.focus_set()

    ttk.Label(frame, text="Score (0-100):").grid(row=0, column=0, sticky="w")
    entry = ttk.Entry(frame, textvariable=entered)
    entry.grid(row=1, column=0, pady=5)
    ttk.Button(frame, text="Add score", command=add_score).grid(row=1, column=1)
    score_list = tk.Listbox(frame, height=5)
    score_list.grid(row=2, column=0, columnspan=2, sticky="ew", pady=5)
    ttk.Label(frame, textvariable=summary).grid(row=3, column=0, columnspan=2)
    ttk.Label(frame, textvariable=feedback).grid(row=4, column=0, columnspan=2, pady=5)
    ttk.Button(frame, text="Reset all", command=reset).grid(row=5, column=0, columnspan=2)
    root.bind("<Return>", lambda event: add_score())
    refresh()
    entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# Add 70 and 90: count 2, average 80.00. Invalid input leaves both unchanged. Reset gives count 0.
#
# TRY IT: Add 0 and 100, try invalid text, reset, and add a new score.
# DISCUSS: Which part stores data, which calculates, and which displays?
