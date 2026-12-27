import keyword

# Check whether a string is a valid identifier
str1 = input("Enter string : ")

if str1.isidentifier() and not keyword.iskeyword(str1):
    print("Valid identifier")
else:
    print("Invalid identifier")
