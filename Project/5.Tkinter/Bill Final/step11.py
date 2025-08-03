import tkinter as tk
from tkinter import messagebox

# Function to handle button click
def show_values():
    # Get values from the input fields
    name = entry_name.get()
    age = entry_age.get()
    email = entry_email.get()

    # Display the values in a message box
    messagebox.showinfo("User Input", f"Name: {name}\nAge: {age}\nEmail: {email}")

# Create the main window
root = tk.Tk()
root.title("Input Form")

# Create input fields and labels
# Name
label_name = tk.Label(root, text="Name:")
label_name.grid(row=0, column=0, padx=10, pady=5)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1, padx=10, pady=5)

# Age
label_age = tk.Label(root, text="Age:")
label_age.grid(row=1, column=0, padx=10, pady=5)
entry_age = tk.Entry(root)
entry_age.grid(row=1, column=1, padx=10, pady=5)

# Email
label_email = tk.Label(root, text="Email:")
label_email.grid(row=2, column=0, padx=10, pady=5)
entry_email = tk.Entry(root)
entry_email.grid(row=2, column=1, padx=10, pady=5)

# Button to submit
submit_button = tk.Button(root, text="Submit", command=show_values)
submit_button.grid(row=3, column=0, columnspan=2, pady=10)

# Run the application
root.mainloop()