import tkinter as tk
from tkinter import messagebox

# Create the main window for the quiz game
root = tk.Tk()  # This creates the window where everything will appear
root.title("India Quiz")  # Set the title of the window
root.geometry("600x600")  # Size of the window

# Label that will show the question
question_label = tk.Label(root, text="Quiz Questions", font=("Arial", 16))
question_label.pack(pady=20)  # This adds space around the question

# List of questions, options, and correct answers
questions = [
    ("What is the capital of India?",  # Question 1
     [("New Delhi", "A"), ("Mumbai", "B"), ("Kolkata", "C"), ("Chennai", "D")],  # Options for Q1
     "A"),  # Correct answer for Q1

    ("Who is the Prime Minister of India?",  # Question 2
     [("Narendra Modi", "A"), ("Rahul Gandhi", "B"), ("Amit Shah", "C"), ("Yogi Adityanath", "D")],  # Options for Q2
     "A")  # Correct answer for Q2
]

# Function to display all questions and options on the same page
def display_all_questions():
    for question_data in questions:
        question_text, options, correct_answer = question_data  # Extract question, options, and correct answer
        question_label = tk.Label(root, text=question_text, font=("Arial", 14))
        question_label.pack(pady=10)

        # Create option buttons for each question
        for option_text, option_letter in options:
            # Create a button for each option
            button = tk.Button(root, text=f"{option_letter}. {option_text}", font=("Arial", 12), width=25, height=2,
                               command=lambda option=option_letter: check_answer(option, correct_answer))
            button.pack(pady=5)  # Add some space between buttons



# Function to check if the selected answer is correct or not
def check_answer(selected_option, correct_answer):
    if selected_option == correct_answer:
        messagebox.showinfo("Correct!", "You selected the correct answer!")
    else:
        messagebox.showerror("Incorrect", "Oops! That's not the correct answer.")



# Display all questions and options when the app runs
display_all_questions()

# Start the game
root.mainloop()
