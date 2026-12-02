print("Enter Five Subject Name out of 100 each: ")
a = int(input("Enter First Subject Marks: "))
b = int(input("Enter Second Subject Marks: "))
c = int(input("Enter Third Subject Marks: "))
d = int(input("Enter Fourth Subject Marks: "))
e = int(input("Enter Fifth Subject Marks: "))

Total_marks = a+b+c+d+e
average_marks = Total_marks/5
percentage = (Total_marks/550) * 100

print("Total Marks: ",Total_marks)
print("Average Marks: ",average_marks)
print("Percentage: ",percentage)