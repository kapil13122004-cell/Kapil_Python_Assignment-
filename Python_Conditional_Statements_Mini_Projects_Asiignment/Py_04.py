# Student Scholarship Eligibility

student_name = input("Enter student name: ")
percentage = float(input("Enter percentage: "))
family_income = float(input("Enter annual family income: "))
attendance = float(input("Enter attendance percentage: "))

if percentage < 0 or percentage > 100 or attendance < 0 or attendance > 100 or family_income < 0:
    print("Invalid input. Check percentage, attendance, and income values.")
else:
    print("\nStudent Name:", student_name)

    if percentage >= 75 and family_income <= 400000 and attendance >= 75:
        if percentage >= 90:
            print("Eligibility Status: Eligible")
            print("Scholarship Category: Full Scholarship")
        else:
            print("Eligibility Status: Eligible")
            print("Scholarship Category: Partial Scholarship")
    else:
        print("Eligibility Status: Not Eligible")
        print("Reason(s):")
        if percentage < 75:
            print("- Percentage is below 75%.")
        if family_income > 400000:
            print("- Annual family income is above Rs. 4,00,000.")
        if attendance < 75:
            print("- Attendance is below 75%.")
