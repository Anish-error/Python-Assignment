sal = int(input("Enter your salary: "))
da = sal/40
hra = sal/40
gross_sal = sal + da + hra
tax = gross_sal * 0.02
net_sal = gross_sal - tax
print("Your Salary: ",sal)
print("D.A. : ",da)
print("H.R.A. : ",hra)
print("Gross Salary: ",gross_sal)
print("Your Tax: ",tax)
print("Net Salary: ",net_sal)