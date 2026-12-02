# Create employee dictionary
employees = {
    101: {"name": "Anish", "department": "IT", "salary": 30000},
    102: {"name": "Amit", "department": "HR", "salary": 25000},
    103: {"name": "Sneha", "department": "Finance", "salary": 40000}
}

# Display employee information
print("Employee Details:")
print(employees)

# 1. Add employee
employees[104] = {
    "name": "Rahul",
    "department": "Sales",
    "salary": 35000
}
print("After Adding:", employees)

# 2. Update employee salary
employees[101]["salary"] = 45000
print("After Updating:", employees)

# 3. Delete employee
del employees[102]
print("After Deleting:", employees)

# 4. Display keys
print("Employee IDs:", employees.keys())

# 5. Display values
print("Employee Details:", employees.values())

# 6. Display key-value pairs
print("Items:", employees.items())

# 7. Search employee using ID
emp_id = int(input("Enter Employee ID to search: "))

if emp_id in employees:
    print("Employee Found:", employees[emp_id])
else:
    print("Employee Not Found")

# 8. Dictionary comprehension
salary = int(input("Enter minimum salary: "))

high_salary = {
    emp_id: details
    for emp_id, details in employees.items()
    if details["salary"] > salary
}

print("Employees earning above salary:", high_salary)