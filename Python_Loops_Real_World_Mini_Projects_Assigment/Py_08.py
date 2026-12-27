# Quiz Application

questions = [
    ("What is the capital of India? ", "delhi"),
    ("Which language is used for Python programming? ", "python"),
    ("How many days are there in a week? ", "7"),
    ("What is 5 multiplied by 6? ", "30"),
    ("Which keyword is used to define a function in Python? ", "def")
]

score = 0

for question, correct_answer in questions:
    answer = input(question).strip().lower()

    if answer == correct_answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect. Correct answer:", correct_answer)

total_questions = len(questions)
percentage = (score / total_questions) * 100

print("\nScore:", score, "/", total_questions)
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Performance: Excellent")
elif percentage >= 60:
    print("Performance: Good")
else:
    print("Performance: Keep Practicing")
