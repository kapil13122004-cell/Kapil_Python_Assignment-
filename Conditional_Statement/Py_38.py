sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))

# Assuming passing marks is 35 (standard in many Indian boards)
if sub1 >= 35 and sub2 >= 35 and sub3 >= 35:
    print("Student passed all subjects.")
else:
    print("Student did not pass all subjects.")
