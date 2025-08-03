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
    


if __name__ == "__main__":
    root = tk.Tk()
    app = RegistrationForm(root)
    root.mainloop()