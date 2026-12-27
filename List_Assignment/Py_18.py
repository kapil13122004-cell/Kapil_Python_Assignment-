# Take user input to create a list and display it.
count = int(input("How many elements do you want to enter? "))
items = []
for i in range(count):
    value = input(f"Enter element {i + 1}: ")
    items.append(value)
print("Your list:", items)
