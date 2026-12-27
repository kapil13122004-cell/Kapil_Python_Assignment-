#Check whether a word exists in a sentence
str1 = input("Enter string : ")
word = input("Enter a word : ")

words_list = str1.split()

if word in words_list:   
    print(f"{word} is present in string")
else:
    print(f"{word} is not present in string")

