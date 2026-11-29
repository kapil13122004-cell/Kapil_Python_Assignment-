amount = float(input("Enter total shopping amount (₹): "))

if amount >= 5000:
    discount_rate = 20
elif amount >= 2000:
    discount_rate = 10
elif amount >= 1000:
    discount_rate = 5
else:
    discount_rate = 0

discount_amount = (amount * discount_rate) / 100
final_bill = amount - discount_amount
print("Original Amount : ₹", amount)
print("Discount        : -₹", discount_amount)
print("Final Bill      : ₹", final_bill)

