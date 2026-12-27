# Create a list of 10 numbers and remove duplicates.
numbers = [10, 20, 10, 30, 40, 20, 50, 30, 60, 10]
unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)
print("Original list:", numbers)
print("Without duplicates:", unique_numbers)
