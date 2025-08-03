# Ask user to pick a menu number
choice = int(input("Enter a number (1: Burger, 2: Pizza, 3: Pasta): "))

# Use match-case to decide
match choice:
    case 1:
        print("Burger 🍔")
    case 2:
        print("Pizza 🍕")
    case 3:
        print("Pasta 🍝")
    case _:
        print("Not on the menu!")
