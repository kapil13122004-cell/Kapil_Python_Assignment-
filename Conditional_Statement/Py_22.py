years = int(input("Enter years of experience: "))
salary = float(input("Enter your current salary: "))

if years < 1:
    bonus = 0
elif years <= 3:
    bonus = salary * 0.10   # 10% bonus
elif years <= 5:
    bonus = salary * 0.15   # 15% bonus
else:
    bonus = salary * 0.20   # 20% bonus

total_salary = salary + bonus

print("Bonus amount:", bonus)
print("Total salary with bonus:", total_salary)
