pin = int(input(("Enter Pin: ")))
total_balance = 10000
if pin == 1234:
    print("You Have Balance of: ₹",total_balance)
    withdraw = int(input("Enter amount to withdraw: "))
    sum = total_balance - withdraw
    print("Amount Withdrawn Sucessfully of ₹",withdraw,"...")
    print("Total Amount Remaining: ₹",sum)
else:
    print("Incorrect PIN...")