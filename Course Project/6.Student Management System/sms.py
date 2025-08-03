# Dictionary to store student data
students = {}

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade: ")
    students[roll] = {
        "Name": name,
        "Age": age,
        "Grade": grade
    }
    print(f"Student {name} added successfully!")

def view_students():
    if not students:
        print(" No student records found.")
        return
    print("\n🎓 Student Records:")
    print("----------------------------")
    for roll, info in students.items():
        print(f"Roll No: {roll}")
        print(f"Name   : {info['Name']}")
        print(f"Age    : {info['Age']}")
        print(f"Grade  : {info['Grade']}")
        print("----------------------------")

def search_student():
    roll = input("Enter Roll Number to Search: ")
    if roll in students:
        print(f"\n Student Found: Roll No: {roll}")
        print(f"Name  : {students[roll]['Name']}")
        print(f"Age   : {students[roll]['Age']}")
        print(f"Grade : {students[roll]['Grade']}")
    else:
        print(" Student not found.")

def update_student():
    roll = input("Enter Roll Number to Update: ")
    if roll in students:
        print(f"Current Details: {students[roll]}")
        name = input("Enter New Name: ")
        age = input("Enter New Age: ")
        grade = input("Enter New Grade: ")
        students[roll] = {
            "Name": name,
            "Age": age,
            "Grade": grade
        }
        print(f" Student {roll} updated successfully!")
    else:
        print(" Student not found.")

def delete_student():
    roll = input("Enter Roll Number to Delete: ")
    if roll in students:
        del students[roll]
        print(f"Student {roll} deleted successfully!")
    else:
        print(" Student not found.")

def main():
    while True:
        print("\n Student Management System ")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
