import tkinter as tk
from tkinter import messagebox
import re

class RegistrationForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration Form")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Variables
        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.confirm_password_var = tk.StringVar()
        self.gender_var = tk.StringVar(value="Male")
        self.country_var = tk.StringVar(value="Select Country")
        self.terms_var = tk.IntVar()
        
        # Create widgets
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="Registration Form", 
            font=("Arial", 20, "bold"), 
            fg="#333"
        )
        title_label.pack(pady=10)
        
        # Frame for form
        form_frame = tk.Frame(self.root, padx=20, pady=10)
        form_frame.pack()
        
        # Name
        tk.Label(form_frame, text="Full Name:", font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.name_var, font=("Arial", 12), width=30).grid(row=0, column=1, pady=5)
        
        # Email
        tk.Label(form_frame, text="Email:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.email_var, font=("Arial", 12), width=30).grid(row=1, column=1, pady=5)
        
        # Password
        tk.Label(form_frame, text="Password:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.password_var, font=("Arial", 12), width=30, show="*").grid(row=2, column=1, pady=5)
        
        # Confirm Password
        tk.Label(form_frame, text="Confirm Password:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.confirm_password_var, font=("Arial", 12), width=30, show="*").grid(row=3, column=1, pady=5)
        
        # Gender
        tk.Label(form_frame, text="Gender:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", pady=5)
        tk.Radiobutton(form_frame, text="Male", variable=self.gender_var, value="Male", font=("Arial", 12)).grid(row=4, column=1, sticky="w", pady=5)
        tk.Radiobutton(form_frame, text="Female", variable=self.gender_var, value="Female", font=("Arial", 12)).grid(row=5, column=1, sticky="w", pady=5)
        
        # Country
        tk.Label(form_frame, text="Country:", font=("Arial", 12)).grid(row=6, column=0, sticky="w", pady=5)
        countries = ["Select Country", "USA", "UK", "Canada", "Australia", "India", "Germany", "France"]
        tk.OptionMenu(form_frame, self.country_var, *countries).grid(row=6, column=1, sticky="ew", pady=5)
        
        # Terms Checkbox
        tk.Checkbutton(
            form_frame, 
            text="I agree to the Terms and Conditions", 
            variable=self.terms_var, 
            onvalue=1, 
            offvalue=0, 
            font=("Arial", 12)
        ).grid(row=7, column=0, columnspan=2, pady=10)
        
        # Register Button
        tk.Button(
            self.root, 
            text="Register", 
            command=self.validate_form, 
            font=("Arial", 14), 
            bg="#4CAF50", 
            fg="white", 
            padx=20, 
            pady=10
        ).pack(pady=20)
        
        # Already have account
        tk.Label(
            self.root, 
            text="Already have an account? Login", 
            font=("Arial", 10), 
            fg="blue", 
            cursor="hand2"
        ).pack()
    
    def validate_form(self):
        # Get all values
        name = self.name_var.get().strip()
        email = self.email_var.get().strip()
        password = self.password_var.get()
        confirm_password = self.confirm_password_var.get()
        gender = self.gender_var.get()
        country = self.country_var.get()
        terms = self.terms_var.get()
        
        # Validation
        if not name:
            messagebox.showerror("Error", "Name is required!")
            return
        
        if not email:
            messagebox.showerror("Error", "Email is required!")
            return
        
        # Email regex validation
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Error", "Invalid email format!")
            return
        
        if not password:
            messagebox.showerror("Error", "Password is required!")
            return
        
        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters!")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords don't match!")
            return
        
        if country == "Select Country":
            messagebox.showerror("Error", "Please select a country!")
            return
        
        if not terms:
            messagebox.showerror("Error", "You must agree to the terms and conditions!")
            return
        
        # If all validations pass
        self.register_user(name, email, password, gender, country)
    
    def register_user(self, name, email, password, gender, country):
        # In a real application, you would save to a database here
        # For this example, we'll just show a success message
        
        messagebox.showinfo(
            "Success", 
            f"Registration Successful!\n\n"
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Gender: {gender}\n"
            f"Country: {country}\n\n"
            f"Account created successfully!"
        )
        
        # Clear form
        self.name_var.set("")
        self.email_var.set("")
        self.password_var.set("")
        self.confirm_password_var.set("")
        self.gender_var.set("Male")
        self.country_var.set("Select Country")
        self.terms_var.set(0)

if __name__ == "__main__":
    root = tk.Tk()
    app = RegistrationForm(root)
    root.mainloop()