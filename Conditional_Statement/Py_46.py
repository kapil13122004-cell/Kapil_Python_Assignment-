grade = input("Enter your grade (A, B, C, D, F): ")

match grade:
    case "A":
        print("Excellent!")
    case "B":
        print("Good job!")
    case "C":
        print("Average - can do better.")
    case "D":
        print("Pass - needs improvement.")
    case "F":
        print("Fail - better luck next time.")
    case _:
        print("Invalid grade! Please enter A, B, C, D, or F.")
