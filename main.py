import tkinter as tk
import json
import os

tasks = []

def save_tasks():
    import json
    with open("todo.json", "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def load_tasks():
    global tasks
    if os.path.exists("todo.json"):
        with open("todo.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)

def add_task():
    task = entry.get()
    if task:
        tasks.append({"task": task, "done": False})
        save_tasks()
        update_list()
        entry.delete(0, tk.END)

def delete_task():
    selected = listbox.curselection()
    if selected:
        tasks.pop(selected[0])
        save_tasks()
        update_list()

def update_list():
    listbox.delete(0, tk.END)
    for task in tasks:
        if task["done"]:
            listbox.insert(tk.END, "☑ " + task["task"])
        else:
            listbox.insert(tk.END, "☐ " + task["task"])

def toggle_task(event):
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        tasks[index]["done"] = not tasks[index]["done"]
        save_tasks()
        update_list()

#----- UI ---
root = tk.Tk()
root.title("Game Lab Task")

root.resizable(False, False)

entry = tk.Entry(root, width=30)
entry.pack()

entry.bind("<Return>", lambda event: add_task())

add_button = tk.Button(root, text="追加", command=add_task)
add_button.pack()

listbox = tk.Listbox(root, width=40)
listbox.pack()

listbox.bind("<Double-Button-1>", toggle_task)

delete_button = tk.Button(root, text="削除", command=delete_task)
delete_button.pack()

load_tasks()
update_list()

root.mainloop()