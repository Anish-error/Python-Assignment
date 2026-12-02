# Student Marks Calculation Using *args and **kwargs

def student_result(name, *marks, **details):

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    return total, average, highest


# Accept student details
name = input("Enter student name: ")

roll = int(input("Enter roll number: "))
student_class = input("Enter class: ")

# Accept subject marks
n = int(input("Enter number of subjects: "))

marks = []

for i in range(n):
    mark = float(input(f"Enter marks of subject {i+1}: "))
    marks.append(mark)

# Function call using *args and **kwargs
total, average, highest = student_result(
    name,
    *marks,
    roll_no=roll,
    class_name=student_class
)

# Display student result
print("\n========== STUDENT RESULT ==========")
print(f"Student Name  : {name}")
print(f"Roll Number   : {roll}")
print(f"Class         : {student_class}")
print("------------------------------------")
print(f"Total Marks   : {total}")
print(f"Average Marks : {average:.2f}")
print(f"Highest Marks : {highest}")
print("====================================")