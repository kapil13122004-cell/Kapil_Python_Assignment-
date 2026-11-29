num = int(input("Enter the number : "))
power = int(input("Enter your power : "))
result = 1
for i in range(1, power+1) :
    result = result * num
print(result)