num = int(input("Enter a number: "))
original = num
rev = 0

while num > 0:
    digit = num % 10          
    rev = rev * 10 + digit   
    num = num // 10       

print("Reversed number:", rev)

if rev == original:
    print("The given number is pelibdrome")
else : 
    print("The given number is not pelindrome")


