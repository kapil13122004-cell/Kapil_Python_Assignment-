# Online Shopping Checkout

customer_name = input("Enter customer name: ")
purchase_amount = float(input("Enter purchase amount: "))
customer_type = input("Enter customer type (Regular/Premium): ").strip().lower()

if purchase_amount < 0:
    print("Invalid purchase amount.")
elif customer_type not in ("regular", "premium"):
    print("Invalid customer type. Enter Regular or Premium.")
else:
    if purchase_amount >= 5000:
        discount_rate = 20
    elif purchase_amount >= 3000:
        discount_rate = 10
    elif purchase_amount >= 1000:
        discount_rate = 5
    else:
        discount_rate = 0

    if customer_type == "premium":
        discount_rate += 5

    discount_amount = purchase_amount * discount_rate / 100
    discounted_amount = purchase_amount - discount_amount

    if discounted_amount >= 2000:
        delivery_charge = 0
    else:
        delivery_charge = 100

    final_amount = discounted_amount + delivery_charge

    print("\nCustomer Name:", customer_name)
    print("Discount:", discount_rate, "%")
    print("Discount Amount: Rs.", discount_amount)
    print("Delivery Charge: Rs.", delivery_charge)
    print("Final Payable Amount: Rs.", final_amount)
