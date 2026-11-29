num = int(input("Enter the number : "))
num_increment = 1

for i in range(1, num + 1):
    for j in range(0, i):
        print(num_increment, end=" ")
    num_increment += 1
    print()
