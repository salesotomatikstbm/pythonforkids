# Define the quiz and answers dictionaries
quiz = {
    "What is the national fruit of India?": ["Apple", "Mango", "Banana"],
    "Which Indian festival is known as the Festival of Lights?": ["Holi", "Eid", "Diwali"]
}

answers = {
    "What is the national fruit of India?": "Mango",
    "Which Indian festival is known as the Festival of Lights?": "Diwali"
}

print("Quiz Dictionary:")
print(quiz)

print("\nAnswers Dictionary:")
print(answers)

print("\nCorrect Answers:")
for question, answer in answers.items():
    print(f"Question: {question} -> Answer: {answer}")
