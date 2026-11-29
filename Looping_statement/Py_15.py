num = int(input("Enter The number : "))
sum_all_digit = 0

while num > 0 :
   digit = num % 10 
   sum_all_digit = sum_all_digit + digit
   num = num // 10
    
print(sum_all_digit)