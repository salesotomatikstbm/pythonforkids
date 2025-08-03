def write_entry():
    entry = input("Write your diary entry: ")
    with open("diary.txt", "a") as file:
        file.write(entry + "\n")
    print("Entry saved!")

def read_entries():
    try:
        with open("diary.txt", "r") as file:
            entries = file.readlines()
            print("Your Diary Entries:")
            for entry in entries:
                print(f"- {entry.strip()}")
    except FileNotFoundError:
        print("No entries found.")

while True:
    action = input("Would you like to write or read entries? (write/read/exit): ").lower()
    if action == 'write':
        write_entry()
    elif action == 'read':
        read_entries()
    elif action == 'exit':
        break
    else:
        print("Invalid choice, please enter 'write', 'read', or 'exit'.")
