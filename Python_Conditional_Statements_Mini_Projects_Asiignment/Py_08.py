# Movie Ticket Booking

customer_name = input("Enter customer name: ")
age = int(input("Enter age: "))
show_type = input("Enter show type (Morning/Evening): ").strip().lower()
day_type = input("Enter day type (Weekday/Weekend): ").strip().lower()

if age < 0:
    print("Invalid age. Age cannot be negative.")
elif show_type not in ("morning", "evening"):
    print("Invalid show type. Enter Morning or Evening.")
elif day_type not in ("weekday", "weekend"):
    print("Invalid day type. Enter Weekday or Weekend.")
else:
    original_price = 200

    if age < 12:
        age_discount = original_price * 50 / 100
    elif age >= 60:
        age_discount = original_price * 30 / 100
    else:
        age_discount = 0

    morning_discount = 30 if show_type == "morning" else 0
    weekend_surcharge = 50 if day_type == "weekend" else 0

    total_discount = age_discount + morning_discount
    final_price = original_price - total_discount + weekend_surcharge

    print("\nCustomer Name:", customer_name)
    print("Original Ticket Price: Rs.", original_price)
    print("Discount: Rs.", total_discount)
    print("Weekend Surcharge: Rs.", weekend_surcharge)
    print("Final Ticket Price: Rs.", final_price)
