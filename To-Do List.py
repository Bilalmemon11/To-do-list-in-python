import tkinter as tk
from tkinter import messagebox
import os

# File to save tasks
TASKS_FILE = "tasks.txt"

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App 📋")
        self.root.geometry("400x500")

        # Task input
        self.task_entry = tk.Entry(root, font=("Arial", 14))
        self.task_entry.pack(pady=10)

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Add Task", command=self.add_task, bg="green", fg="white").grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Delete Task", command=self.delete_task, bg="red", fg="white").grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Save Tasks", command=self.save_tasks, bg="blue", fg="white").grid(row=0, column=2, padx=5)

        # Task list
        self.task_listbox = tk.Listbox(root, font=("Arial", 12), selectmode=tk.SINGLE, width=40, height=15)
        self.task_listbox.pack(pady=10)

        # Load tasks from file
        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task.")

    def delete_task(self):
        try:
            selected = self.task_listbox.curselection()
            self.task_listbox.delete(selected)
        except:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def save_tasks(self):
        tasks = self.task_listbox.get(0, tk.END)
        with open(TASKS_FILE, "w") as file:
            for task in tasks:
                file.write(task + "\n")
        messagebox.showinfo("Success", "Tasks saved successfully!")

    def load_tasks(self):
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, "r") as file:
                for task in file.readlines():
                    self.task_listbox.insert(tk.END, task.strip())

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
