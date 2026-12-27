# Number Guessing Game

secret_number = 37
attempts = 0
won = False

while attempts < 5:
    guess = int(input("Guess the secret number (1-100): "))
    attempts += 1

    if guess == secret_number:
        print("Correct! You guessed the number.")
        won = True
        break
    elif guess < secret_number:
        print("Too low")
    else:
        print("Too high")

if won:
    print("Result: You Win!")
else:
    print("Result: You Lose!")
    print("The secret number was:", secret_number)

print("Attempts Used:", attempts)
