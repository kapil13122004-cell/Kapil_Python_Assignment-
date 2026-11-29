status = input("Enter result code (P, F, C): ")

match status:
    case "P":
        print("Pass - Congratulations! You cleared the exam.")
    case "F":
        print("Fail - You did not clear the exam.")
    case "C":
        print("Compartment - You need to reappear in one subject.")
    case _:
        print("Invalid result code! Please enter P, F, or C.")
