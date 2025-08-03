quiz = {
    "What is the national fruit of India?": ["Apple", "Mango", "Banana"],
    "Which Indian festival is known as the Festival of Lights?": ["Holi", "Eid", "Diwali"]
}

print("Quiz Questions:")
for question, options in quiz.items():
    print(f"\n{question}")
    
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")
