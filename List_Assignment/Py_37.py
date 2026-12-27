# Create a list and check whether it is a palindrome.
items = [1, 2, 3, 2, 1]
if items == items[::-1]:
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")
