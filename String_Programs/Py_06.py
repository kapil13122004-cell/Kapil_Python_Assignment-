#Check whether a string starts with a given substring
str1 = input("Enter string : ")
str_sub = input("Enter sub-string : ")
if str1.startswith(str_sub) :
    print(f"this string start with {str_sub}")
else :
    print("This string is not start with sub string")