# Grocery Shopping Cart Manager
# Each cart entry is [item name, quantity, unit price].

cart = []

while True:
    print("\n1. Add item  2. Remove item  3. Update quantity")
    print("4. View cart  5. Finish")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        name = input("Item name: ").strip()
        quantity = int(input("Quantity: "))
        price = float(input("Unit price: Rs. "))
        if not name or quantity <= 0 or price < 0:
            print("Enter a valid name, positive quantity and non-negative price.")
        else:
            cart.append([name, quantity, price])
            print("Item added.")
    elif choice == "2":
        name = input("Enter item name to remove: ").strip()
        matching = next((item for item in cart if item[0].lower() == name.lower()), None)
        if matching:
            cart.remove(matching)
            print("Item removed.")
        else:
            print("Item not found.")
    elif choice == "3":
        name = input("Enter item name to update: ").strip()
        matching = next((item for item in cart if item[0].lower() == name.lower()), None)
        if matching:
            quantity = int(input("Enter new quantity: "))
            if quantity > 0:
                matching[1] = quantity
                print("Quantity updated.")
            else:
                print("Quantity must be greater than zero.")
        else:
            print("Item not found.")
    elif choice == "4":
        print("\nSHOPPING CART")
        for item in cart:
            print(item[0], "| Qty:", item[1], "| Unit price: Rs.", item[2],
                  "| Total: Rs.", item[1] * item[2])
    elif choice == "5":
        break
    else:
        print("Invalid option.")

subtotal = sum(item[1] * item[2] for item in cart)
discount = subtotal * 0.10 if subtotal >= 3000 else 0
grand_total = subtotal - discount

top_three = sorted(cart, key=lambda item: item[1] * item[2], reverse=True)[:3]

print("\nFINAL INVOICE")
for item in cart:
    print(item[0], "|", item[1], "x Rs.", item[2],
          "= Rs.", item[1] * item[2])
print("Subtotal: Rs.", subtotal)
print("Discount: Rs.", discount)
print("Grand Total: Rs.", grand_total)
print("\nTop three most expensive items:")
for item in top_three:
    print(item[0], "- Rs.", item[1] * item[2])
