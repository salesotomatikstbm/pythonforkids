question = "What is the national fruit of India?"
options = ["Apple", "Mango", "Banana"]
correct_answer = "Mango"
user_choice = "Mango"

print(f"Question: {question}")
print("Options:")
for i, option in enumerate(options):
    print(f"{i + 1}. {option}")

print(f"\nYour choice: {user_choice}")
if user_choice == correct_answer:
    print("Correct!")
else:
    print("Wrong!")

final_score = 1
print(f"Your final score is: {final_score}/1")
