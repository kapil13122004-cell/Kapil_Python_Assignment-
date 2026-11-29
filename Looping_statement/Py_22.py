num = int(input("Enter your number : "))
even_sum_digit = 0
digit = 0
while num > 0 :
    digit = num % 10 
    if digit % 2 ==0 :
       even_sum_digit = even_sum_digit + digit 
    num = num // 10
print(even_sum_digit)
   