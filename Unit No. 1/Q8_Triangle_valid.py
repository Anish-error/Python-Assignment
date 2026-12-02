a = float(input("Enter First side: "))
b = float(input("Enter Second side: "))
c = float(input("Enter Third side: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Equilateral Triangle...")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle...")
    else:
        print("Scalene Triangle...")
else:
    print("Invalid Triangle...")