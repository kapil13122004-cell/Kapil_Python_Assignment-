#Count the number of words in a sentence
str1 = input("Enter string : ")
count  = 0
word_list = str1.split()
print(word_list)
for i in word_list:
    count = count +1
print(count)

#or

#str1 = input("Enter string : ")
#word_list = str1.split()
#print(len(word_list))
