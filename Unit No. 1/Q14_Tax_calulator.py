sal = int(input("Enter Your Salary: "))
if 0 <= sal <= 225000:
    print("No tax deducted...")
elif 225001 < sal < 500000:
    print("5% tax deducted..." )
    tax = sal * 0.05
    print("Your Tax Deducted: ",tax)
elif 500001 < sal < 1000000:
    print("10% tax deducted..." )
    tax = sal * 0.10
    print("Your Tax Deducted: ",tax)
elif 1000001 < sal < 1500000:
    print("15% tax deducted..." )
    tax = sal * 0.15
    print("Your Tax Deducted: ",tax)
elif 1500001 < sal :
    print("18% tax deducted..." )
    tax = sal * 0.18
    print("Your Tax Deducted: ",tax)
else:
    print("Enter Amount Neatly: ")

