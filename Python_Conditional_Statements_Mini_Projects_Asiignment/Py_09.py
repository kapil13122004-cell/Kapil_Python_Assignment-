# Insurance Premium Calculator

customer_name = input("Enter customer name: ")
age = int(input("Enter age: "))
occupation_risk = input("Enter occupation risk (Low/Medium/High): ").strip().lower()
smoker = input("Is the customer a smoker? (Yes/No): ").strip().lower()

if age < 0:
    print("Invalid age.")
elif occupation_risk not in ("low", "medium", "high"):
    print("Invalid occupation risk. Choose Low, Medium, or High.")
elif smoker not in ("yes", "no"):
    print("Invalid smoking status. Enter Yes or No.")
elif age < 18:
    print("Customer Name:", customer_name)
    print("Eligibility: Not Eligible (age must be at least 18).")
else:
    base_premium = 10000
    additional_charges = 0

    if age > 50:
        additional_charges += 5000

    if occupation_risk == "high":
        additional_charges += 7000
    elif occupation_risk == "medium":
        additional_charges += 3000

    if smoker == "yes":
        additional_charges += 5000

    final_premium = base_premium + additional_charges

    print("\nCustomer Name:", customer_name)
    print("Eligibility: Eligible")
    print("Base Premium: Rs.", base_premium)
    print("Additional Charges: Rs.", additional_charges)
    print("Final Premium: Rs.", final_premium)

    if additional_charges >= 10000:
        print("Risk Message: High Risk Policy")
    else:
        print("Risk Message: Standard Risk Policy")
