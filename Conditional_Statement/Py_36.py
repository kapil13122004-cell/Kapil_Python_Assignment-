age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible for a standard driving license (gear vehicles & cars).")
elif age >= 16:
    print("Eligible for a learner's license for gearless two-wheelers (up to 50cc) with parental consent.")
else:
    print("Not eligible for a driving license.")
