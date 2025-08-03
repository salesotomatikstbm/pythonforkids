import tkinter as tk

# Create the main window for the quiz game
root = tk.Tk()  # This creates the window where everything will appear
root.title("India Quiz")  # Set the title of the window
root.geometry("600x600")  # Size of the window

# Label that will show the question
question_label = tk.Label(root, text="Quiz Questions", font=("Arial", 16))
question_label.pack(pady=20)  # This adds space around the question

# List of questions and options
questions = [
    ("What is the capital of India?",  # Question 1
     [("New Delhi", "A"), ("Mumbai", "B"), ("Kolkata", "C"), ("Chennai", "D")]),  # Options for Q1

    ("Who is the Prime Minister of India?",  # Question 2
     [("Narendra Modi", "A"), ("Rahul Gandhi", "B"), ("Amit Shah", "C"), ("Yogi Adityanath", "D")])  # Options for Q2
]



# Start the game
root.mainloop()
