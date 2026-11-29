num = int(input("Enter your number : "))
temp = num
count = 0

while temp > 0:
    count = count + 1
    temp = temp // 10

temp = num
armstrong_sum = 0

while temp > 0:
    digit = temp % 10
    armstrong_sum = armstrong_sum + (digit ** count)
    temp = temp // 10

if armstrong_sum == num:
    print("Number is Armstrong number")
else:
    print("Number is not Armstrong number")
