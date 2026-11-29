year = int(input("Enter a year: "))
if year % 100 == 0 and year % 400 == 0:
    print(f"{year} is both a century year and a leap year.")
else:
    print(f"{year} is not both a century year .")
