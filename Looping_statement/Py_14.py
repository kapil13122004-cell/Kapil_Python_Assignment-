num = int(input("Enter the number : "))
a = 0 
b = 1
count = 0

while count < num:
    print(a)
    next_num = a+b
    a = b
    b = next_num
    count += 1
    