
# Welcome message (using ASCII art instead of Unicode emojis)
print("**************************************")
print("* Welcome to the Grading System App! *")
print("**************************************")
print("--------------------------------------")

# Ask user to enter their marks
marks = float(input("Enter your marks (0-100): "))

# Check if marks are within valid range
if marks < 0 or marks > 100:
    print("!!! Invalid marks! Please enter a value between 0 and 100.")
else:
    # Determine grade using if-elif-else
    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 50:
        grade = "D"
    else:
        grade = "F (Fail)"

    # Display the result
    print("\n=== Your Grade:", grade, "===")
    if grade == "F (Fail)":
        print("Don't worry! Try harder next time.")
    else:
        print("Congratulations! Keep it up!")

print("\nThanks for using the Grading System App!")