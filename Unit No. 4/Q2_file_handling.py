# 1. Create and open file in write mode
f = open("student.txt", "w")

# Accept student details
name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

# Write details into file
f.write("Student Name: " + name + "\n")
f.write("Roll Number: " + roll + "\n")
f.write("Marks: " + marks + "\n")

f.close()
print("\nStudent details saved successfully!")


# 2. Read and display complete file
f = open("student.txt", "r")

print("\n--- Student Details ---")
print(f.read())

f.close()


# 3. Append additional student records
f = open("student.txt", "a")

name = input("Enter another student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")

f.write("\nStudent Name: " + name + "\n")
f.write("Roll Number: " + roll + "\n")
f.write("Marks: " + marks + "\n")

f.close()
print("\nNew student record added!")


# 4. Read file line by line
f = open("student.txt", "r")

print("\n--- All Student Records ---")

for line in f:
    print(line, end="")

f.close()