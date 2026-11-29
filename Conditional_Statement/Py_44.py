signal = input("Enter traffic light color (Red, Yellow, Green): ")

match signal:
    case "Red" | "red":
        print("Stop!")
    case "Yellow" | "yellow":
        print("Slow down and get ready to stop.")
    case "Green" | "green":
        print("Go!")
    case _:
        print("Invalid signal color! Please enter Red, Yellow, or Green.")
