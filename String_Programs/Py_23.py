# Check whether a string is a palindrome
str1 = input("Enter string : ")
str2 = str1[::-1]
if str1 == str2:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
