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





# Start the Tkinter event loop
root.mainloop()
