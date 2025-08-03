import tkinter as tk
from tkinter import messagebox

# Quiz data
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Kolkata", "New Delhi", "Chennai"],
        "answer": "New Delhi"
    },
    {
        "question": "Which is the official language of Tamil Nadu?",
        "options": ["Telugu", "Malayalam", "Tamil", "Kannada"],
        "answer": "Tamil"
    },
    {
        "question": "Which river is known as the 'Ganga of the South'?",
        "options": ["Godavari", "Kaveri", "Krishna", "Yamuna"],
        "answer": "Kaveri"
    },
    {
        "question": "Who is known as the 'Father of the Indian Constitution'?",
        "options": ["Mahatma Gandhi", "Jawaharlal Nehru", "B.R. Ambedkar", "Sardar Patel"],
        "answer": "B.R. Ambedkar"
    },
    {
        "question": "Which famous festival in Tamil Nadu is known for its bull-taming tradition?",
        "options": ["Pongal", "Diwali", "Jallikattu", "Navaratri"],
        "answer": "Jallikattu"
    }
]

# Global variables
current_question = 0
score = 0

# Function to check the answer
def check_answer():
    global score, current_question
    selected_option = option_var.get()
    if selected_option == questions[current_question]["answer"]:
        score += 1
    current_question += 1
    if current_question < len(questions):
        show_question()
    else:
        show_result()

# Function to display the current question
def show_question():
    question_label.config(text=questions[current_question]["question"])
    for i, option in enumerate(questions[current_question]["options"]):
        option_buttons[i].config(text=option, value=option)
    option_var.set(None)  # Clear previous selection

# Function to display the final result
def show_result():
    messagebox.showinfo("Quiz Result", f"Your score is {score}/{len(questions)}")
    root.quit()

# Create the main window
root = tk.Tk()
root.title("Quiz Application")
root.geometry("400x300")

# Question label
question_label = tk.Label(root, text="", wraplength=380, font=("Arial", 12))
question_label.pack(pady=20)

# Radio buttons for options
option_var = tk.StringVar()
option_buttons = []
for i in range(4):
    button = tk.Radiobutton(root, text="", variable=option_var, font=("Arial", 10))
    button.pack(anchor="w", padx=20)
    option_buttons.append(button)

# Next button
next_button = tk.Button(root, text="Next", command=check_answer, font=("Arial", 12))
next_button.pack(pady=20)

# Start the quiz
show_question()

# Run the application
root.mainloop()