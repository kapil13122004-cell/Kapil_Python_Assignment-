line = input("Enter a string : ")
count = 0

for ch in line:
    if ch in "AIOUEaioue":
        pass                
    elif ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
        count = count + 1 


print(count)
