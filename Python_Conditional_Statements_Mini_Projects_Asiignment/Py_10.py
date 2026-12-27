# Restaurant Bill and Service Charge

customer_name = input("Enter customer name: ")
food_bill = float(input("Enter food bill amount: "))
membership = input("Are you a member? (Yes/No): ").strip().lower()

if food_bill < 0:
    print("Invalid bill amount.")
elif membership not in ("yes", "no"):
    print("Invalid membership status. Enter Yes or No.")
else:
    if food_bill >= 5000:
        discount_rate = 15
    elif food_bill >= 3000:
        discount_rate = 10
    elif food_bill >= 1000:
        discount_rate = 5
    else:
        discount_rate = 0

    if membership == "yes":
        discount_rate += 5

    discount_amount = food_bill * discount_rate / 100
    amount_after_discount = food_bill - discount_amount
    service_charge = amount_after_discount * 5 / 100
    final_amount = amount_after_discount + service_charge

    print("\nCustomer Name:", customer_name)
    print("Original Bill: Rs.", food_bill)
    print("Discount:", discount_rate, "%")
    print("Discount Amount: Rs.", discount_amount)
    print("Service Charge: Rs.", service_charge)
    print("Final Payable Amount: Rs.", final_amount)

    if final_amount >= 5000:
        print("Thank you for being a valued customer")
