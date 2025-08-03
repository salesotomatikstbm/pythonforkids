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
        
     
if __name__ == "__main__":
    root = tk.Tk()
    app = RegistrationForm(root)
    root.mainloop()