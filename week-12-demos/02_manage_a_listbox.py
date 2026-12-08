"""Demo 2: Keep a list and its displayed contents synchronized."""

# PROBLEM
# Add study tasks and remove a selected task. Tasks last only while the window is open.
#
# INPUTS: Nonblank task text and a list selection.
# OUTPUTS: An updated task list and feedback.
#
# PLAN (PSEUDOCODE)
# 1. Store tasks in a Python list.
# 2. Refresh the listbox after each change.
# 3. Guard removal when nothing is selected.

import tkinter as tk
from tkinter import ttk


def main():
    root = tk.Tk()
    root.title('Keep a list and its displayed contents synchronized')
    frame = ttk.Frame(root, padding=20)
    frame.grid(row=0, column=0, sticky="nsew")
    tasks = []
    entered_task = tk.StringVar()
    feedback = tk.StringVar(value="Add a task to begin.")

    def refresh():
        task_list.delete(0, tk.END)
        for task in tasks:
            task_list.insert(tk.END, task)

    def add_task():
        task = entered_task.get().strip()
        if task == "":
            feedback.set("Enter a task before adding.")
            return
        tasks.append(task)
        refresh()
        entered_task.set("")
        entry.focus_set()
        feedback.set(f"Tasks: {len(tasks)}")

    def remove_task():
        selected = task_list.curselection()
        if len(selected) == 0:
            feedback.set("Select a task to remove.")
            return
        tasks.pop(selected[0])
        refresh()
        feedback.set(f"Tasks: {len(tasks)}")

    ttk.Label(frame, text="New task:").grid(row=0, column=0, sticky="w")
    entry = ttk.Entry(frame, textvariable=entered_task, width=35)
    entry.grid(row=1, column=0, padx=5)
    ttk.Button(frame, text="Add", command=add_task).grid(row=1, column=1)
    task_list = tk.Listbox(frame, width=45, height=6, exportselection=False)
    task_list.grid(row=2, column=0, columnspan=2, pady=10)
    ttk.Button(frame, text="Remove selected", command=remove_task).grid(row=3, column=0)
    ttk.Label(frame, textvariable=feedback).grid(row=4, column=0, columnspan=2, pady=5)
    entry.bind("<Return>", lambda event: add_task())
    entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# Add Read, then Practise; select Read and remove it. Only Practise remains; count is 1.
#
# TRY IT: Remove with no selection, add spaces, and remove the last task.
# DISCUSS: Why use one list as the source for every refresh?
