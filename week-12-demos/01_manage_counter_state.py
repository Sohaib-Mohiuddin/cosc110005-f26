"""Demo 1: Maintain state between button events."""

# PROBLEM
# Count completed practice tasks and allow the student to reset the count.
#
# INPUTS: Add and Reset button clicks.
# OUTPUTS: The current count.
#
# PLAN (PSEUDOCODE)
# 1. Initialize an integer Tk variable.
# 2. Increment it in the Add callback.
# 3. Set it to zero in the Reset callback.

import tkinter as tk
from tkinter import ttk


def main():
    root = tk.Tk()
    root.title('Maintain state between button events')
    frame = ttk.Frame(root, padding=20)
    frame.grid(row=0, column=0, sticky="nsew")
    completed = tk.IntVar(value=0)

    def add_task():
        completed.set(completed.get() + 1)

    def reset():
        completed.set(0)

    ttk.Label(frame, text="Tasks completed:").grid(row=0, column=0, columnspan=2)
    ttk.Label(frame, textvariable=completed).grid(row=1, column=0, columnspan=2, pady=10)
    ttk.Button(frame, text="Complete one task", command=add_task).grid(row=2, column=0, padx=5)
    ttk.Button(frame, text="Reset", command=reset).grid(row=2, column=1, padx=5)
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# Three Add clicks display 3; Reset displays 0; another Add displays 1.
#
# TRY IT: Reset twice and verify that the count remains zero.
# DISCUSS: Why must the count be initialized outside the Add callback?
