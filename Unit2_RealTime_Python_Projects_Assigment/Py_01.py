# College Attendance Tracker
# Each lecture is stored as a list of Present/Absent entries.

student_count = int(input("Enter number of students: "))
lecture_count = int(input("Enter number of lectures: "))

if student_count <= 0 or lecture_count <= 0:
    print("Students and lectures must both be greater than zero.")
else:
    roll_numbers = []
    for i in range(student_count):
        roll_numbers.append(input(f"Enter roll number for student {i + 1}: "))

    attendance_records = []

    for lecture in range(lecture_count):
        print(f"\nLecture {lecture + 1}")
        lecture_attendance = []
        for roll in roll_numbers:
            status = input(f"Roll {roll} (P/A): ").strip().upper()
            while status not in ("P", "A"):
                print("Enter P for Present or A for Absent.")
                status = input(f"Roll {roll} (P/A): ").strip().upper()
            lecture_attendance.append(status)
        attendance_records.append(lecture_attendance)

    report = []
    for student_index in range(student_count):
        present_count = 0
        for lecture_index in range(lecture_count):
            if attendance_records[lecture_index][student_index] == "P":
                present_count += 1

        percentage = present_count / lecture_count * 100
        report.append([roll_numbers[student_index], present_count, percentage])

    print("\nATTENDANCE REPORT")
    for record in report:
        print("Roll:", record[0], "| Present:", record[1],
              "| Attendance:", round(record[2], 2), "%")

    defaulter_report = sorted(
        [record for record in report if record[2] < 75],
        key=lambda record: record[2]
    )

    print("\nDEFAULTER LIST (below 75%)")
    if defaulter_report:
        for record in defaulter_report:
            print("Roll:", record[0], "| Attendance:", round(record[2], 2), "%")
    else:
        print("No defaulters.")

    with open("attendance_report.txt", "w", encoding="utf-8") as file:
        file.write("Attendance Report\n")
        for record in report:
            file.write(
                f"Roll: {record[0]}, Present: {record[1]}, "
                f"Attendance: {record[2]:.2f}%\n"
            )
        file.write("\nDefaulter List (below 75%)\n")
        for record in defaulter_report:
            file.write(f"Roll: {record[0]}, Attendance: {record[2]:.2f}%\n")

    print("\nReport saved to attendance_report.txt")
