# Find the index of a specific element using index().
fruits = ["apple", "banana", "mango", "orange"]
item = "mango"
if item in fruits:
    print(item, "is at index", fruits.index(item))
else:
    print(item, "is not in the list")
