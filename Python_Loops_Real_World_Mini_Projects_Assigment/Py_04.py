# Shopping Cart Total

product_count = int(input("Enter number of products: "))

if product_count <= 0:
    print("Number of products must be greater than 0.")
else:
    subtotal = 0

    for product in range(1, product_count + 1):
        print(f"\nProduct {product}")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative. This item is skipped.")
        else:
            item_total = price * quantity
            subtotal += item_total
            print("Item Subtotal: Rs.", item_total)

    if subtotal >= 3000:
        discount = subtotal * 0.10
    else:
        discount = 0

    discounted_amount = subtotal - discount
    if discounted_amount < 1500:
        delivery_charge = 100
    else:
        delivery_charge = 0

    final_amount = discounted_amount + delivery_charge

    print("\nSubtotal: Rs.", subtotal)
    print("Discount: Rs.", discount)
    print("Delivery Charge: Rs.", delivery_charge)
    print("Final Payable Amount: Rs.", final_amount)
