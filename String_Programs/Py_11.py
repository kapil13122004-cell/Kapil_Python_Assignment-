#Count how many times a particular character appears in a string
str1 = input("Enter string: ")
counted = ""

#for i in str1:
#    if i not in counted:
#       count = 0
#        for j in range(0, len(str1)):
#            if i == str1[j]:
#               count += 1
#        print(f"{i}: {count}")
#       counted += i
for i in str1: 
    if i not in counted :
        print(f"{i} apprears {str1.count(i)} times")            
        counted += i
