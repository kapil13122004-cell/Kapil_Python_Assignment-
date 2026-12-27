# Create a list and find common elements between two lists.
first = [10, 20, 30, 40, 50]
second = [30, 40, 60, 70]
common = []
for item in first:
    if item in second and item not in common:
        common.append(item)
print("Common elements:", common)
