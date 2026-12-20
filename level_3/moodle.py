# QUESTION:
# Given an array of strings like "Name,age,salary" Find the employee name who has the maximum salary.

# For example:

# Test	Result
# find_max_salary_employee([ "Emily,24,85000", "Sophia,29,45000", "Olivia,31,120000" ])
# Olivia


employees = ["Emily,24,85000", "Sophia,29,45000", "Olivia,31,120000"]

max_salary = -1
highest_paid_employee = ""

for i in range(len(employees)):
    name, age, salary = employees[i].split(",")
    salary = int(salary)
    
    if salary > max_salary:
        max_salary = salary
        highest_paid_employee = name

print(highest_paid_employee)




# employees = ["Emily,24,85000", "Sophia,29,45000", "Olivia,31,120000"]

# max_salary = -1
# highest_paid_employee = ""

# for i in range(len(employees)):
#     parts = employees[i].split(",")
#     salary = int(parts[2])
    
#     if salary > max_salary:
#         max_salary = salary
#         highest_paid_employee = parts[0]

# print(highest_paid_employee)

