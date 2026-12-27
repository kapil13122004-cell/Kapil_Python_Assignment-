# Remove duplicate characters from a string
str1 = input("Enter string : ")
result = ""

for ch in str1:
    if ch not in result:
        result = result + ch

print(result)
