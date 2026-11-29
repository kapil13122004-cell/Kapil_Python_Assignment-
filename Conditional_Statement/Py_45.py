print("--- Food Menu ---")
print("1. Vada Pav - Rs. 20")
print("2. Masala Dosa - Rs. 60")
print("3. Veg Biryani - Rs. 120")
print("4. Paneer Thali - Rs. 150")

choice = int(input("Enter your food choice (1-4): "))

match choice:
    case 1:
        print("You ordered Vada Pav. Total bill = Rs. 20")
    case 2:
        print("You ordered Masala Dosa. Total bill = Rs. 60")
    case 3:
        print("You ordered Veg Biryani. Total bill = Rs. 120")
    case 4:
        print("You ordered Paneer Thali. Total bill = Rs. 150")
    case _:
        print("Invalid choice! Please select between 1 and 4.")
