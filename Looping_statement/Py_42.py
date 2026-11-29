num = int(input("Enter limit"))
square_sum = 0
for i in range(1, num+1) :
    for j in range(1,num+1) : 
        if i == j*j :
           square_sum = square_sum + i
print(square_sum)