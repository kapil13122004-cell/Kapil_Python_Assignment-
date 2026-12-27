# Employee Payroll Summary

employee_count = int(input("Enter number of employees: "))

if employee_count <= 0:
    print("Number of employees must be greater than 0.")
else:
    total_net_payroll = 0

    for employee in range(1, employee_count + 1):
        print(f"\nEmployee {employee}")
        name = input("Enter employee name: ")
        basic_salary = float(input("Enter basic salary: Rs. "))
        overtime_hours = float(input("Enter overtime hours: "))

        if basic_salary < 0 or overtime_hours < 0:
            print("Salary and overtime hours cannot be negative. Employee skipped.")
        else:
            overtime_pay = overtime_hours * 200
            gross_salary = basic_salary + overtime_pay

            if gross_salary >= 50000:
                deduction_rate = 0.10
            else:
                deduction_rate = 0.05

            deduction = gross_salary * deduction_rate
            net_salary = gross_salary - deduction
            total_net_payroll += net_salary

            print("Employee Name:", name)
            print("Gross Salary: Rs.", gross_salary)
            print("Deduction: Rs.", deduction)
            print("Net Salary: Rs.", net_salary)

    print("\nEmployee Count:", employee_count)
    print("Total Net Payroll: Rs.", total_net_payroll)
