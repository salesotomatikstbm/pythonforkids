
contacts = {}

# Add a new contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    # Add to dictionary
    contacts[name] = {
        "Phone": phone,
        "Email": email,
        "Address": address
    }
    print("Contact added!")

# View all contacts
def view_contacts():
    if len(contacts) == 0:
        print("No contacts found.")
    else:
        for name in contacts:
            print("----------------------")
            print("Name   :", name)
            print("Phone  :", contacts[name]["Phone"])
            print("Email  :", contacts[name]["Email"])
            print("Address:", contacts[name]["Address"])

# Search for a contact
def search_contact():
    name = input("Enter Name to Search: ")
    if name in contacts:
        print("Contact found!")
        print("Phone  :", contacts[name]["Phone"])
        print("Email  :", contacts[name]["Email"])
        print("Address:", contacts[name]["Address"])
    else:
        print("Contact not found.")

# Update a contact
def update_contact():
    name = input("Enter Name to Update: ")
    if name in contacts:
        phone = input("Enter New Phone: ")
        email = input("Enter New Email: ")
        address = input("Enter New Address: ")
        contacts[name]["Phone"] = phone
        contacts[name]["Email"] = email
        contacts[name]["Address"] = address
        print("Contact updated!")
    else:
        print("Contact not found.")

# Delete a contact
def delete_contact():
    name = input("Enter Name to Delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted!")
    else:
        print("Contact not found.")

# Main menu using while loop and if-else
while True:
    print("\nContact Book")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter choice (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
