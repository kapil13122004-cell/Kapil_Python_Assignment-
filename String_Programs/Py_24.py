#Extract only digits from a string
#str1 = input("Enter string : ")
#for i in str1 : 
 #   if i in  "0123456789" :
   #     print(i)

str1 = input("Enter string : ")
digits = ""
for i in str1:
    if i.isdigit(): 
        digits += i
print("Extracted digits:", digits)
