Alphabet = input("Enter your letter : ")

if Alphabet in "AEIOUaeiou":
    print("The letter is a Vowel")
elif (Alphabet >= "A" and Alphabet <= "Z") or (Alphabet >= "a" and Alphabet <= "z"):
    print("The letter is a Consonant")
else:
    print("Invalid input! Please enter a letter, not a number or symbol.")
