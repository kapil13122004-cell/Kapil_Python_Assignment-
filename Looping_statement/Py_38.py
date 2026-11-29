num = int(input("Enter number : "))
small_digit = 9 

if num == 0:
    small_digit = 0
else:
    while num > 0:
        digit = num % 10
        if small_digit > digit:
            small_digit = digit
        num = num // 10

print(small_digit)
