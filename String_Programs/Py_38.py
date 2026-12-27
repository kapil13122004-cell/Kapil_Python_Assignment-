# Find the shortest word in a sentence
str1 = input("Enter string : ")
word_list = str1.split()

if len(word_list) > 0:
    shortest = word_list

    for word in word_list:
        if len(word) < len(shortest):
            shortest = word

    print("Shortest word:", shortest)
else:
    print("No words entered.")
