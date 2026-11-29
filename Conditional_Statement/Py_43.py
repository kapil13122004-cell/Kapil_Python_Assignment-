month = int(input("Enter month number (1-12): "))

match month:
    case 1:
        print("January - 31 days")
    case 2:
        print("February - 28 or 29 days")
    case 3:
        print("March - 31 days")
    case 4:
        print("April - 30 days")
    case 5:
        print("May - 31 days")
    case 6:
        print("June - 30 days")
    case 7:
        print("July - 31 days")
    case 8:
        print("August - 31 days")
    case 9:
        print("September - 30 days")
    case 10:
        print("October - 31 days")
    case 11:
        print("November - 30 days")
    case 12:
        print("December - 31 days")
    case _:
        print("Invalid month number! Please enter 1 to 12.")
