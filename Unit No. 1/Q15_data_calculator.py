data = float(input("Enter your data usage in GB: "))
if data <= 5:
    price = data * 10
    print("Your Cost: ",price)
elif data <= 10:
    price = data * 12
    print("Your Cost: ",price)
elif data <= 20:
    price = data * 15
    print("Your Cost: ",price)
elif data <= 100:
    price = data * 30
    print("Your Cost: ",price)
else:
    print("Enter GB data neatly...")