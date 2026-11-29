num = int(input("Enter your number : "))
is_prime = True

if num <= 1:
    print("The number is not prime")
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime == True:
        print("The number", num, "is prime")
    else:
        print("The number is not prime")
