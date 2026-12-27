str1 = input("Enter string : ")
wordlist = str1.split()

is_title = True

for word in wordlist :
    if not word.istitle():  
        is_title = False
        break
if is_title :
    print("String is in title case")
else:
    print("String is not in title case")
