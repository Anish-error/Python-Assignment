a = int(input("Enter first Number: "))
b = int(input("Enter second Number: "))
c = int(input("Enter third Number: "))
if a > b and a > c:
    print("A is Greater than B and C")
if b > a and b > c:
    print("B is Greater than A and C")
else:
    print("C is Greater than A and B")