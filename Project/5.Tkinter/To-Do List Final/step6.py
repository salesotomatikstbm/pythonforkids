import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("To-Do List")  # Set the title of the window
root.geometry("400x400")  # Size of the window

# Create a label
label = tk.Label(root, text="Your Name", font=("Arial", 16))
label.pack(pady=10)


# Create a label
label = tk.Label(root, text="To-Do List", font=("Arial", 16))
label.pack(pady=10)


# Create an entry field to type the task
task_entry = tk.Entry(root, font=("Arial", 14), width=30)
task_entry.pack(pady=10)

# Function to add a task to the list
def add_task():
    task = task_entry.get()  # Get the task from the entry field
    if task:  # If the task is not empty
        tasks_listbox.insert(tk.END, task)  # Add the task to the listbox
        task_entry.delete(0, tk.END)  # Clear the entry field

# Create a button to add the task
add_button = tk.Button(root, text="Add Task", font=("Arial", 12), width=20, command=add_task)
add_button.pack(pady=5)



# Create a listbox to display the tasks
tasks_listbox = tk.Listbox(root, font=("Arial", 12), width=40, height=10)
tasks_listbox.pack(pady=10)



# Function to remove a selected task from the list
def remove_task():
    try:
        task_index = tasks_listbox.curselection()  # Get the index of the selected task
        tasks_listbox.delete(task_index)  # Remove the selected task from the listbox
    except IndexError:
        pass  # If no task is selected, do nothing



# Create a button to remove the selected task
remove_button = tk.Button(root, text="Remove Task", font=("Arial", 12), width=20, command=remove_task)
remove_button.pack(pady=5)

# Start the Tkinter event loop
root.mainloop()
