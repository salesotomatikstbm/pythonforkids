class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_student(self):
        print(f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}")

students = []

def add_student():
    name = input("Enter student's name: ")
    age = input("Enter student's age: ")
    grade = input("Enter student's grade: ")
    students.append(Student(name, age, grade))
    print("Student added!")

def display_students():
    print("Student List:")
    for student in students:
        student.display_student()

while True:
    action = input("Would you like to add or display students? (add/display/exit): ").lower()
    if action == 'add':
        add_student()
    elif action == 'display':
        display_students()
    elif action == 'exit':
        break
    else:
        print("Invalid choice, please enter 'add', 'display', or 'exit'.")
