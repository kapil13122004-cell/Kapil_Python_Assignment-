age = int(input("Enter your age: "))
weight = float(input("Enter your weight (in kg): "))

if 18 <= age <= 65 and weight >= 45:
    print("You are eligible to donate blood.")
else:
    print("You are not eligible to donate blood.")
