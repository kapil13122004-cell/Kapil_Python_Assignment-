month_num = int(input("Enter month number (1-12): "))

match month_num:
    case 1:
        print("1 - January")
    case 2:
        print("2 - February")
    case 3:
        print("3 - March")
    case 4:
        print("4 - April")
    case 5:
        print("5 - May")
    case 6:
        print("6 - June")
    case 7:
        print("7 - July")
    case 8:
        print("8 - August")
    case 9:
        print("9 - September")
    case 10:
        print("10 - October")
    case 11:
        print("11 - November")
    case 12:
        print("12 - December")
    case _:
        print("Invalid month number! Please enter a number between 1 and 12.")
