#Check whether a string end with a given substring
str1 = input("Enter string : ")
str_sub = input("Enter sub-string : ")
if str1.endswith(str_sub) :
    print(f"this string ends with {str_sub}")
else :
    print("This string is not start with sub string")