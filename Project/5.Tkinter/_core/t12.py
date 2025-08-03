# Get two strings from the user
string1 = input("Enter the first string: ")
string2 = input("Enter the second string: ")

# Compare the strings
if string1 == string2:
    print("The strings are equal.")
else:
    print("The strings are not equal.")

# Compare lengths
if len(string1) > len(string2):
    print(f"'{string1}' is longer than '{string2}'.")
elif len(string1) < len(string2):
    print(f"'{string2}' is longer than '{string1}'.")
else:
    print("Both strings are of the same length.")

# Compare alphabetical order
if string1 < string2:
    print(f"'{string1}' comes before '{string2}' in alphabetical order.")
elif string1 > string2:
    print(f"'{string2}' comes before '{string1}' in alphabetical order.")
else:
    print("Both strings are the same in alphabetical order.")