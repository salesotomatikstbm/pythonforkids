import tkinter as tk
from tkinter import messagebox, ttk

# Function to handle button click
def show_values():
    # Get values from the input fields
    name = entry_name.get()
    age = entry_age.get()
    email = entry_email.get()
    gender = gender_var.get()
    hobbies = [hobby for hobby, var in hobbies_vars.items() if var.get()]
    address = text_address.get("1.0", tk.END).strip()
    country = combo_country.get()
    languages = [listbox_languages.get(i) for i in listbox_languages.curselection()]

    # Prepare the message to display
    message = (
        f"Name: {name}\n"
        f"Age: {age}\n"
        f"Email: {email}\n"
        f"Gender: {gender}\n"
        f"Hobbies: {', '.join(hobbies) if hobbies else 'None'}\n"
        f"Address: {address}\n"
        f"Country: {country}\n"
        f"Languages: {', '.join(languages) if languages else 'None'}"
    )

    # Display the values in a message box
    messagebox.showinfo("User Input", message)

# Create the main window
root = tk.Tk()
root.title("Enhanced Input Form")

# Create input fields and labels
# Name
label_name = tk.Label(root, text="Name:")
label_name.grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1, padx=10, pady=5)

# Age
label_age = tk.Label(root, text="Age:")
label_age.grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_age = tk.Entry(root)
entry_age.grid(row=1, column=1, padx=10, pady=5)

# Email
label_email = tk.Label(root, text="Email:")
label_email.grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_email = tk.Entry(root)
entry_email.grid(row=2, column=1, padx=10, pady=5)

# Gender (Radio Buttons)
label_gender = tk.Label(root, text="Gender:")
label_gender.grid(row=3, column=0, padx=10, pady=5, sticky="w")
gender_var = tk.StringVar(value="Male")  # Default value
radio_male = tk.Radiobutton(root, text="Male", variable=gender_var, value="Male")
radio_male.grid(row=3, column=1, padx=10, pady=5, sticky="w")
radio_female = tk.Radiobutton(root, text="Female", variable=gender_var, value="Female")
radio_female.grid(row=3, column=1, padx=10, pady=5, sticky="e")

# Hobbies (Checkboxes)
label_hobbies = tk.Label(root, text="Hobbies:")
label_hobbies.grid(row=4, column=0, padx=10, pady=5, sticky="w")
hobbies_vars = {
    "Reading": tk.BooleanVar(),
    "Swimming": tk.BooleanVar(),
    "Coding": tk.BooleanVar(),
}
for i, (hobby, var) in enumerate(hobbies_vars.items()):
    checkbox = tk.Checkbutton(root, text=hobby, variable=var)
    checkbox.grid(row=4 + i, column=1, padx=10, pady=2, sticky="w")

# Address (Text Area)
label_address = tk.Label(root, text="Address:")
label_address.grid(row=7, column=0, padx=10, pady=5, sticky="w")
text_address = tk.Text(root, height=4, width=30)
text_address.grid(row=7, column=1, padx=10, pady=5)

# Country (Drop-down)
label_country = tk.Label(root, text="Country:")
label_country.grid(row=8, column=0, padx=10, pady=5, sticky="w")
combo_country = ttk.Combobox(root, values=["USA", "Canada", "UK", "Australia", "India"])
combo_country.grid(row=8, column=1, padx=10, pady=5)
combo_country.set("USA")  # Default value

# Programming Languages (Multi-select Listbox)
label_languages = tk.Label(root, text="Languages:")
label_languages.grid(row=9, column=0, padx=10, pady=5, sticky="w")
listbox_languages = tk.Listbox(root, selectmode=tk.MULTIPLE)
listbox_languages.grid(row=9, column=1, padx=10, pady=5)
for language in ["Python", "Java", "C++", "JavaScript", "Go"]:
    listbox_languages.insert(tk.END, language)

# Button to submit
submit_button = tk.Button(root, text="Submit", command=show_values)
submit_button.grid(row=10, column=0, columnspan=2, pady=10)

# Run the application
root.mainloop()