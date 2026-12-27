# Bank Transaction History

opening_balance = float(input("Enter opening balance: Rs. "))
transaction_count = int(input("Enter number of transactions: "))

if opening_balance < 0 or transaction_count < 0:
    print("Opening balance and transaction count cannot be negative.")
else:
    balance = opening_balance
    deposit_count = 0
    successful_withdrawals = 0
    rejected_withdrawals = 0

    for transaction in range(1, transaction_count + 1):
        print(f"\nTransaction {transaction}")
        transaction_type = input("Enter transaction type (Deposit/Withdrawal): ").strip().lower()
        amount = float(input("Enter transaction amount: Rs. "))

        if amount <= 0:
            print("Rejected: Amount must be greater than zero.")
            if transaction_type == "withdrawal":
                rejected_withdrawals += 1
        elif transaction_type == "deposit":
            balance += amount
            deposit_count += 1
            print("Deposit successful. Current balance: Rs.", balance)
        elif transaction_type == "withdrawal":
            if amount <= balance:
                balance -= amount
                successful_withdrawals += 1
                print("Withdrawal successful. Current balance: Rs.", balance)
            else:
                rejected_withdrawals += 1
                print("Withdrawal rejected: Insufficient balance.")
        else:
            print("Invalid transaction type.")

    print("\nFinal Balance: Rs.", balance)
    print("Deposit Count:", deposit_count)
    print("Successful Withdrawal Count:", successful_withdrawals)
    print("Rejected Withdrawal Count:", rejected_withdrawals)

    if balance < 1000:
        print("Warning: Balance is below Rs. 1,000.")
