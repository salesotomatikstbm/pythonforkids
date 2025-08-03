quiz = {
    "What is the national fruit of India?": ["Apple", "Mango", "Banana"],
    "Which Indian festival is known as the Festival of Lights?": ["Holi", "Eid", "Diwali"],
    "What is the capital city of India?": ["New Delhi", "Mumbai", "Kolkata"]
}


answers = {
    "What is the national fruit of India?": "Mango",
    "Which Indian festival is known as the Festival of Lights?": "Diwali",
    "What is the capital city of India?": "New Delhi"
}

print("Welcome to the Indian National Quiz Game!")
score = 0


for question, options in quiz.items():
    print(f"\n{question}")
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")
    
 
    try:
        choice = int(input("Enter the number of your choice: "))
        if choice < 1 or choice > len(options):
            print("Invalid choice, please select a number from the options.")
            continue

        
        if options[choice - 1] == answers[question]:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    except ValueError:
        print("Invalid input! Please enter a number.")


print(f"\nYour final score is {score}/{len(quiz)}")
