#Count the number of consonants in a string
str1 = input("Enter your number : ")
count = 0
for i in str1.lower():
    if i in "aieou" or not i.isalpha():
        pass
    else :
        count = count + 1
print(count)

#for i in str1.lower():
   # if i.isalpha() or i not in #"aeiou":
 #       count += 1
#print(count)

