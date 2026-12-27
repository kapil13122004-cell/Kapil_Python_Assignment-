#Find the length of a string without using len()
string = input("Enter string : ")
count = 0
for i in string:
    count += 1
print(count)