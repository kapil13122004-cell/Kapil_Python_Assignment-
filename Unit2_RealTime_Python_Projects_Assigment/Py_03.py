# Hospital OPD Token Queue

waiting_queue = []
average_consultation_time = float(input("Average consultation time per patient (minutes): "))

while True:
    print("\n1. Register patient  2. Register emergency  3. Serve patient")
    print("4. Cancel token  5. View queue  6. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        patient = input("Patient name: ").strip()
        if patient:
            waiting_queue.append(patient)
            print("Token number:", len(waiting_queue), "- Patient added.")
    elif choice == "2":
        patient = input("Emergency patient name: ").strip()
        if patient:
            waiting_queue.insert(0, patient)
            print("Emergency patient placed at the front of the queue.")
    elif choice == "3":
        if waiting_queue:
            served = waiting_queue.pop(0)
            print("Now serving:", served)
        else:
            print("No patients are waiting.")
    elif choice == "4":
        patient = input("Patient name to cancel: ").strip()
        if patient in waiting_queue:
            position = waiting_queue.index(patient)
            waiting_queue.remove(patient)
            print("Token cancelled from position", position + 1)
        else:
            print("Patient not found in queue.")
    elif choice == "5":
        print("\nCURRENT OPD QUEUE")
        if not waiting_queue:
            print("Queue is empty.")
        for position, patient in enumerate(waiting_queue, start=1):
            print("Position:", position, "| Patient:", patient,
                  "| Estimated wait:", position * average_consultation_time, "minutes")
        print("Queue length:", len(waiting_queue))
    elif choice == "6":
        break
    else:
        print("Invalid option.")
