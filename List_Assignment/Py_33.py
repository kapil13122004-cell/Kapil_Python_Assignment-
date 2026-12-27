# Create a list and find the second largest distinct number.
numbers = [10, 40, 20, 50, 40, 30]
unique_numbers = sorted(set(numbers), reverse=True)
if len(unique_numbers) >= 2:
    print("Second largest number:", unique_numbers[1])
else:
    print("There is no second largest distinct number.")
