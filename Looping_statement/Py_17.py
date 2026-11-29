num = int(input("Enter your number : "))
max_digit = 0
while num > 0 :
    digit = num % 10 
    if max_digit < digit :
        max_digit = digit
    num = num // 10 
print(max_digit)