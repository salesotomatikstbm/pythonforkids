# Ask user to enter their mood
mood = input("How are you feeling today? (happy/sad/tired): ")

# Use if-elif-else to suggest an activity
if mood == "happy":
    print("Go out and celebrate!")
elif mood == "sad":
    print("Watch a funny movie!")
else:
    print("Take a short nap and rest.")
