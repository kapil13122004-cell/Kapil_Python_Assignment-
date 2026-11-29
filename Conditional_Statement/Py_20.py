age = int(input("Enter your age: "))

if age < 5:
    print("Ticket is Free")
elif age < 18:
    print("Ticket price is ₹100")
elif age < 60:
    print("Ticket price is ₹200")
else:
    print("Ticket price is ₹120")
