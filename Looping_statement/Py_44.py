line = input("Enter string : ")
pos = 0
line_new = ""
for i in line :
    if pos % 2 == 0 :
        line_new = line_new + i
    pos = pos + 1
print(line_new,end = "")
