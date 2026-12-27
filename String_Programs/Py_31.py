#Remove punctuation marks from a string

str1 = input("Enter string : ")
str2 = ""
for i in str1 : 
    if i.isalnum() or i.isspace(): 
        str2 = str2 + i 
print(str2)
