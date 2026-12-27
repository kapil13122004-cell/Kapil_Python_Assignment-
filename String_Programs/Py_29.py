str1 = input("Enter string : ")
replacement = input("Enter word to replace : ")
replcewith = input("Enter word for replacement : ")

word_list = str1.split()

for i in range(len(word_list)) :       
    if word_list[i] == replacement:   
        word_list[i] = replcewith
result = " ".join(word_list)           
print(result)
