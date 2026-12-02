math = int(input("Enter Mathematics Marks: "))
physics = int(input("Enter Physics Marks: "))
chemistry = int(input("Enter Chemistry Marks: "))
total = math + physics + chemistry
percent = (total/300) * 100
if math >= 35 and physics >= 35 and chemistry >= 35 and percent >= 35:
    print("You are eligible for Addmission...")
else:
    print("You are not eligible for Addmission...")