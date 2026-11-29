line = input(" Enter string : ")
reverse_line = ""
for ch in line :
    reverse_line = ch + reverse_line
    
if reverse_line == line :
    print("This is palindrome")
else :
    print("This is not palinedrome")