# Find the longest word in a sentence
str1 = input("Enter string : ")
word_list = str1.split()

longest = ""

for word in word_list:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)
