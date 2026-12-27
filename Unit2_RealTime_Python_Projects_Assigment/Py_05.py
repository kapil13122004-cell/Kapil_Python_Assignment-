# Dynamic Tax and Discount Calculator

tax_rules = {
    "essential": lambda amount: amount * 0.05,
    "standard": lambda amount: amount * 0.12,
    "electronics": lambda amount: amount * 0.18,
    "luxury": lambda amount: amount * 0.28
}

coupon_rules = {
    "SAVE10": lambda amount: amount * 0.10,
    "SAVE500": lambda amount: 500 if amount >= 2000 else 0,
    "WELCOME": lambda amount, rate=0.05: amount * rate
}

item_count = int(input("Number of product categories/items: "))
subtotal = 0
total_tax = 0

for index in range(item_count):
    print(f"\nItem {index + 1}")
    category = input("Category (essential/standard/electronics/luxury): ").strip().lower()
    amount = float(input("Item amount before tax: Rs. "))

    if category not in tax_rules or amount < 0:
        print("Invalid category or amount. Item skipped.")
    else:
        tax = tax_rules[category](amount)
        subtotal += amount
        total_tax += tax
        print("Tax:", round(tax, 2))

coupon = input("\nEnter coupon code (or press Enter for none): ").strip().upper()
taxable_total = subtotal + total_tax

if coupon in coupon_rules:
    discount = coupon_rules[coupon](taxable_total)
else:
    discount = 0
    if coupon:
        print("Coupon not recognized; no discount applied.")

final_amount = taxable_total - discount
print("\nINVOICE")
print("Subtotal: Rs.", round(subtotal, 2))
print("Total Tax: Rs.", round(total_tax, 2))
print("Coupon Discount: Rs.", round(discount, 2))
print("Final Amount: Rs.", round(final_amount, 2))
