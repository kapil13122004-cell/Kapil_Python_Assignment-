attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter marks: "))

# Assuming minimum 75% attendance and 40 marks are required
if attendance >= 75 and marks >= 40:
    print("Eligible for the exam.")
else:
    print("Not eligible for the exam.")
