age = int(input("Enter your age: "))
sal = int(input("Enter Your Salary: "))
credit_score = float(input("Enter Your Credit Score out of 10: "))
if age >= 18 and sal >= 25000 and credit_score >= 4:
    print("You are eligible for loan...")
else:
    print("You are not eligible for loan...")