# Count uppercase and lowercase letters separately
str1 = input("Enter string : ")

upper_count = 0
lower_count = 0

for ch in str1:
    if ch.isupper():
        upper_count = upper_count + 1
    elif ch.islower():
        lower_count = lower_count + 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)
