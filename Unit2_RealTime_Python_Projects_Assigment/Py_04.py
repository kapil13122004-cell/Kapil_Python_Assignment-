# Multi-Criteria Student Ranking Tool

students = [
    {"name": "Aarav", "cgpa": 9.1, "attendance": 92},
    {"name": "Diya", "cgpa": 9.1, "attendance": 96},
    {"name": "Kabir", "cgpa": 8.8, "attendance": 90},
    {"name": "Meera", "cgpa": 9.5, "attendance": 88},
    {"name": "Riya", "cgpa": 8.8, "attendance": 95}
]

sort_options = {
    "1": lambda student: (-student["cgpa"], -student["attendance"], student["name"].lower()),
    "2": lambda student: (-student["attendance"], student["name"].lower()),
    "3": lambda student: (student["name"].lower())
}

while True:
    print("\n1. Rank by CGPA, then attendance, then name")
    print("2. Rank by attendance")
    print("3. Rank by name")
    print("4. Exit")
    choice = input("Choose ranking criterion: ").strip()

    if choice == "4":
        break
    if choice in sort_options:
        ranked = sorted(students, key=sort_options[choice])
        print("\nRANKED STUDENTS")
        for rank, student in enumerate(ranked, start=1):
            print(rank, student["name"], "| CGPA:", student["cgpa"],
                  "| Attendance:", student["attendance"], "%")
    else:
        print("Invalid choice.")
