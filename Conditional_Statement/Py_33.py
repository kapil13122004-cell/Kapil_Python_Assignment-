age = int(input("Enter your age: "))
income = float(input("Enter your monthly income (in ₹): "))
credit_score = int(input("Enter your CIBIL/credit score: "))

# Standard eligibility criteria: Age 21-60, Monthly Income >= ₹25,000, Credit Score >= 700
if 21 <= age <= 60 and income >= 25000 and credit_score >= 700:
    print("You are eligible to apply for a loan.")
else:
    print("You are not eligible to apply for a loan.")
