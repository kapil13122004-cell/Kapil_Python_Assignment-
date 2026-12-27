# Student Marks and Grade Report

student_count = int(input("Enter number of students: "))

if student_count <= 0:
    print("Number of students must be greater than 0.")
else:
    total_marks = 0
    pass_count = 0
    fail_count = 0

    for student in range(1, student_count + 1):
        print(f"\nStudent {student}")
        name = input("Enter student name: ")
        marks = float(input("Enter marks out of 100: "))

        if marks < 0 or marks > 100:
            print("Invalid marks. Enter marks between 0 and 100.")
        else:
            if marks >= 75:
                grade = "A"
            elif marks >= 60:
                grade = "B"
            elif marks >= 50:
                grade = "C"
            elif marks >= 40:
                grade = "D"
            else:
                grade = "Fail"

            print("Student:", name)
            print("Grade:", grade)
            total_marks += marks

            if marks >= 40:
                pass_count += 1
            else:
                fail_count += 1

    valid_count = pass_count + fail_count
    if valid_count > 0:
        print("\nClass Average:", total_marks / valid_count)
    print("Pass Count:", pass_count)
    print("Fail Count:", fail_count)
