import tkinter as tk
from tkinter import messagebox

# Create the main window for the quiz game
root = tk.Tk()  # This creates the window where everything will appear
root.title("India Quiz")  # Set the title of the window
root.geometry("600x400")  # Size of the window


# Label that will show the question
question_label = tk.Label(root, text="Quiz Questions", font=("Arial", 16))
question_label.pack(pady=20)  # This adds space around the question


# Start the game
root.mainloop()




