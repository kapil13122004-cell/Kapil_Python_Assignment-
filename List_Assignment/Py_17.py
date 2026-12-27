# Create a list of mixed data types and display it.
mixed_list = [101, "Kapil", 72.5, True, 3 + 2j]
print("Mixed data type list:", mixed_list)
for item in mixed_list:
    print(item, "->", type(item).__name__)
