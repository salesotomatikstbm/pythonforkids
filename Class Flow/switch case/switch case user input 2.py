# Ask user to pick a day number
day = int(input("Enter a number (1: Monday, 2: Tuesday, 3: Wednesday, 4: Thursday, 5: Friday): "))

# Use match-case to suggest an activity
match day:
    case 1:
        print("Monday - Time to plan the week!")
    case 2:
        print("Tuesday - Focus on studies!")
    case 3:
        print("Wednesday - Midweek exercise!")
    case 4:
        print("Thursday - Try something creative!")
    case 5:
        print("Friday - Movie night!")
    case _:
        print("Invalid day number!")
