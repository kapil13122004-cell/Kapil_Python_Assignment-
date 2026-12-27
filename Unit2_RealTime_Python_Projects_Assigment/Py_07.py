# Payroll Processing Pipeline

from functools import reduce
from operator import add

employees = [
    {"name": "Asha", "basic": 40000, "hra": 8000, "da": 4000, "bonus_eligible": True, "pan_valid": True},
    {"name": "Rohan", "basic": 52000, "hra": 10000, "da": 5000, "bonus_eligible": True, "pan_valid": True},
    {"name": "Neha", "basic": 30000, "hra": 6000, "da": 3000, "bonus_eligible": False, "pan_valid": False},
    {"name": "Vikram", "basic": 65000, "hra": 12000, "da": 7000, "bonus_eligible": True, "pan_valid": True}
]

gross_salaries = list(map(
    lambda employee: employee["basic"] + employee["hra"] + employee["da"],
    employees
))

bonus_eligible = list(filter(lambda employee: employee["bonus_eligible"], employees))
net_pay = list(map(
    lambda employee, gross: gross + (gross * 0.05 if employee["bonus_eligible"] else 0),
    employees, gross_salaries
))

total_outflow = reduce(add, net_pay, 0)
employee_payments = list(zip([employee["name"] for employee in employees], net_pay))

print("PAYROLL REGISTER")
for name, pay in employee_payments:
    print(name, "- Net Pay: Rs.", round(pay, 2))

print("\nBonus Eligible Employees:", len(bonus_eligible))
print("Total Salary Outflow: Rs.", round(total_outflow, 2))
print("Any employee gross salary above Rs. 1,00,000:",
      any(gross > 100000 for gross in gross_salaries))
print("All employees have valid PAN:", all(employee["pan_valid"] for employee in employees))
