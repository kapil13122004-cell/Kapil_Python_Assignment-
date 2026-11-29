print("--- Select Language ---")
print("1. English")
print("2. Hindi")
print("3. Marathi")
print("4. Spanish")

choice = int(input("Enter your language choice (1-4): "))

match choice:
    case 1:
        print("You selected English. Hello!")
    case 2:
        print("You selected Hindi. Namaste!")
    case 3:
        print("You selected Marathi. Namaskar!")
    case 4:
        print("You selected Spanish. Hola!")
    case _:
        print("Invalid choice! Please select 1 to 4.")
