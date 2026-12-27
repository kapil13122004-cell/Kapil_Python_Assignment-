# Hotel Room Booking System

guest_name = input("Enter guest name: ")
room_type = input("Enter room type (Standard/Deluxe/Suite): ").strip().lower()
nights = int(input("Enter number of nights: "))

if nights <= 0:
    print("Invalid number of nights. Nights must be greater than 0.")
else:
    if room_type == "standard":
        rate_per_night = 2000
    elif room_type == "deluxe":
        rate_per_night = 3500
    elif room_type == "suite":
        rate_per_night = 6000
    else:
        rate_per_night = -1

    if rate_per_night == -1:
        print("Invalid room type. Choose Standard, Deluxe, or Suite.")
    else:
        room_charge = rate_per_night * nights

        if nights >= 10:
            discount_rate = 20
        elif nights >= 5:
            discount_rate = 10
        else:
            discount_rate = 0

        discount_amount = room_charge * discount_rate / 100
        final_amount = room_charge - discount_amount

        print("\nGuest Name:", guest_name)
        print("Room Type:", room_type.title())
        print("Number of Nights:", nights)
        print("Room Charge: Rs.", room_charge)
        print("Discount:", discount_rate, "%")
        print("Discount Amount: Rs.", discount_amount)
        print("Final Booking Amount: Rs.", final_amount)
