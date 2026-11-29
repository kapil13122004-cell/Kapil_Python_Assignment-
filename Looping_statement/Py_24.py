line = input("Enter a string : ")
count = 0 
for ch in line:
    if ch in "AEIOUaeiou" :
        count = count + 1
print(count)