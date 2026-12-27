# Find the ASCII value of each character in a string
ascii_char = " !\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"

str1 = input("Enter a string: ")
for ch in str :        
    for i in range(len(ascii)) :      
        if ascii_chars[i] == ch :
            print(f"ASCII value of '{ch}' is {i + 32}")
            break
