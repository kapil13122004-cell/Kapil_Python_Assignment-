num = float(input("Enter a number: "))

# Exclusive check (10 and 50 are NOT included)
if 10 < num < 50:
    print(f"{num} lies between 10 and 50.")
else:
    print(f"{num} does not lie between 10 and 50.")
