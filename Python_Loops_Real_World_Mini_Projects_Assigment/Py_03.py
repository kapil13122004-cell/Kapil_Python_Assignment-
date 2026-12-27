# ATM PIN Verification

correct_pin = "1234"
attempts = 0
access_granted = False

while attempts < 3:
    entered_pin = input("Enter your 4-digit PIN: ")
    attempts += 1

    if entered_pin == correct_pin:
        access_granted = True
        print("Access Granted")
        break
    else:
        remaining = 3 - attempts
        if remaining > 0:
            print("Incorrect PIN. Attempts remaining:", remaining)

if not access_granted:
    print("Card Temporarily Locked")

print("Attempts Used:", attempts)
