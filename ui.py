import tkinter as tk
from functools import partial
from tkinter import messagebox
import commands 

def handle_update(id, title, app):
    if not title:
        messagebox.showerror(
            title= "Edit Task",
            message="Cannot update with empty task!",
            parent=app)
    else:
        commands.update_task(id, {"title:title"})
        show_all_tasks_frame(app)

def handle_delete(id, app):
    commands.delete_task(id)
    show_all_tasks_frame(app)


def submit_task(title, app):
    if not title:
         messagebox.showerror(
            title="Add Task",
            message= "Cannot add empty task!",
            parent=app) 
    else:
        commands.save_task({"title": title})
        show_all_tasks_frame(app)

def show_edit_task_frame(task, app):
    frame = tk.Frame(master=app)
    frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    label = tk.Label(master=frame, text="Edit task", font=("Arial", "bold"))
    label.grid(row=0, column=0,columnspan=2, pady=10)

# Add an entry widget and show the task title
    entry = tk.Entry(master=frame, width=30)
    entry.insert(0, task["title"])
    entry.grid(row=1, column=0, colomunspan=2, pady=5)


# Add a button with text Update for saving the changes 
    update_btn = tk.Button(
        master=frame,
        text="update",
        width=12,
        command=lambda:handle_update(task["_id"], entry.get(), app)
    )

# Add a button with text Back / Cancel to remove the frame
    cancel_btn = tk.Button(
    master=frame,
    text="Cancel",
    width=12,
    command=lambda: frame.destroy())
    cancel_btn.grid(row=2, sticky="w", columnspan=2)
    frame.tkraise() 

def show_add_task_frame(app):
    frame = tk.Frame(master=app)
    frame.grid(row=0, column=0, sticky="nsew", padx=2, pady=20)

    label = tk.Label(master=frame, text="What do you want to do?", font=("Arial", "bold"))
    label.grid(row=1,)

   ;j6y     
    entry = tk.Entry(master=frame)
    entry.grid()
    btn = tk.Button(
        master=frame,
        text="Submit",
        command=lambda: submit_task(entry.get(),app))
    btn.grid()


def show_all_tasks_frame(app):
    frame = tk.Frame(master=app)
    frame.grid(row= 0, column= 0, sticky="nsew", padx= 10, pady= 10)

    tasks = commands.get_tasks().to_list()
    for task in tasks:
        checkbtn = tk.Checkbutton(master=frame, text=task["title"])
        checkbtn.grid(row=tasks.index(task), column=0) 

        edit_btn = tk.Button(
            master=frame,
            text= "Edit", 
            command=partial(show_edit_task_frame, task, app))  
        edit_btn.grid( row=tasks.index(task), column=2)

        add_btn = tk.Button

        btn = tk.Button(master=frame, text="delete", command=partial(handle_delete, task["_id"], app))
        btn.grid(row=tasks.index(task), column=1)

    btn = tk.Button(master=frame, text="Add Task", command=lambda:show_add_task_frame(app))
    btn.grid(row=len(tasks) +5, column=1)

    frame.tkraise()
