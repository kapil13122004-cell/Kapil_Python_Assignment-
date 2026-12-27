# Daily Expense Tracker

days = int(input("Enter number of days: "))

if days <= 0:
    print("Number of days must be greater than 0.")
else:
    total_expense = 0
    highest_expense = 0

    for day in range(1, days + 1):
        expense = float(input(f"Enter expense for day {day}: "))
        if expense < 0:
            print("Expense cannot be negative. Please enter again.")
            expense = float(input(f"Enter valid expense for day {day}: "))

        total_expense += expense
        if expense > highest_expense:
            highest_expense = expense

    average_expense = total_expense / days

    print("\nTotal Expense: Rs.", total_expense)
    print("Average Daily Expense: Rs.", average_expense)
    print("Highest Daily Expense: Rs.", highest_expense)

    if total_expense > 5000:
        print("Budget Status: Budget Alert")
    else:
        print("Budget Status: Within Budget")
