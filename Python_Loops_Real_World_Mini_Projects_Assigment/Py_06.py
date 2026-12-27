# Electricity Usage Analyzer

days = int(input("Enter number of days: "))

if days <= 0:
    print("Number of days must be greater than 0.")
else:
    total_units = 0
    high_usage_days = 0
    maximum_usage = 0

    for day in range(1, days + 1):
        units = float(input(f"Enter electricity units for day {day}: "))

        if units < 0:
            print("Units cannot be negative. Please enter again.")
            units = float(input(f"Enter valid units for day {day}: "))

        total_units += units

        if units > 10:
            high_usage_days += 1

        if units > maximum_usage:
            maximum_usage = units

    average_usage = total_units / days

    print("\nTotal Units:", total_units)
    print("Average Daily Usage:", average_usage)
    print("High-Usage Day Count:", high_usage_days)
    print("Maximum Daily Usage:", maximum_usage)

    if total_units > 300:
        print("Usage Status: High Usage")
    else:
        print("Usage Status: Normal Usage")
