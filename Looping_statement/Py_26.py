ascii_chars = " !\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"

line = input("Enter your string : ")

for ch in line:
    code = 32
    for item in ascii_chars:
        if item == ch:
            print(ch, code)
            break
        code = code + 1
