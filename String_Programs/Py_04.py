#Count the number of vowels in a string
str1 = input("Enter string : ")
count = 0
#for i in str1 :
    #if i in "AEIOUaeiou" :
        #count = count + 1
#print(count)
for i in str1.lower():
    if i in "aeiou":
        count += 1
print(count)


