num = int(input("Enter your number : "))
Odd_digit_sum = 0
digit = 0 
while num > 0 :
    if num % 2 != 0 : 
        digit = num % 10
        Odd_digit_sum = Odd_digit_sum + digit
    num = num//10
print(Odd_digit_sum)