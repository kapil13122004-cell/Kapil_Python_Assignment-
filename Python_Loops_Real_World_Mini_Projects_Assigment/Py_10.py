# Multiplication Table and Number Analyzer

number = int(input("Enter a positive integer for multiplication table: "))
start = int(input("Enter range start: "))
end = int(input("Enter range end: "))

if number <= 0:
    print("Multiplication table number must be positive.")
else:
    print(f"\nMultiplication Table of {number}")
    for i in range(1, 11):
        print(number, "x", i, "=", number * i)

if start > end:
    print("\nInvalid range: start must not be greater than end.")
else:
    even_count = 0
    odd_count = 0
    total = 0

    for value in range(start, end + 1):
        total += value

        if value % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    print("\nEven Count:", even_count)
    print("Odd Count:", odd_count)
    print("Sum of Range:", total)
