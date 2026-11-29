balance = 10000

print("--- ATM Menu ---")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Exit")

choice = int(input("Enter your choice (1-4): "))

match choice:
    case 1:
        print("Current Balance = Rs.", balance)
    case 2:
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance = balance + amount
            print("Deposited successfully! New Balance = Rs.", balance)
        else:
            print("Invalid amount! Please enter a positive value.")
    case 3:
        amount = float(input("Enter amount to withdraw: "))
        if 0 < amount <= balance:
            balance = balance - amount
            print("Please collect your cash. Remaining Balance = Rs.", balance)
        elif amount > balance:
            print("Insufficient balance!")
        else:
            print("Invalid amount!")
    case 4:
        print("Thank you for using the ATM. Goodbye!")
    case _:
        print("Invalid choice! Please select 1 to 4.")
