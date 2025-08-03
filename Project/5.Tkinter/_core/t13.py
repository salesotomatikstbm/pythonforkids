# Hardcoded values for different data types

# 1. String
name = "Alice"

# 2. Integer
age = 25

# 3. Float
height = 1.75

# 4. Boolean
is_student = True

# 5. List of favorite hobbies
hobbies = ["reading", "swimming", "coding"]

# 6. Tuple of coordinates (latitude, longitude)
coordinates = (37.7749, -122.4194)

# 7. Dictionary of personal details
personal_details = {
    "Name": name,
    "Age": age,
    "Height": height,
    "Is Student": is_student,
    "Hobbies": hobbies,
    "Coordinates": coordinates,
}

print(personal_details)

# 8. Set of unique letters in the name
unique_letters = set(name.lower())

# Display all the data
print("--- Personal Details ---")
for key, value in personal_details.items():
    print(f"{key}: {value}")

print("\nUnique letters in your name:", unique_letters)