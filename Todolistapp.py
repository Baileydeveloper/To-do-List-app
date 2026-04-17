import tkinter as tk

root = tk.Tk()
root.title("To-Do App")
root.geometry("400x400")

# Eingabefeld
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# Liste für Aufgaben
listbox = tk.Listbox(root, width=40)
listbox.pack(pady=10)

# Funktion: Aufgabe hinzufügen
def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

# Button
button = tk.Button(root, text="Hinzufügen", command=add_task)
button.pack()
def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)

delete_button = tk.Button(root, text="Löschen", command=delete_task)
delete_button.pack(pady=5)
def save_tasks():
    tasks = listbox.get(0, tk.END)
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

save_button = tk.Button(root, text="Speichern", command=save_tasks)
save_button.pack(pady=5)
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                listbox.insert(tk.END, line.strip())
    except:
        pass
load_tasks()
root.mainloop()
