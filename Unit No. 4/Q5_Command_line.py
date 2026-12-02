import sys

# Check number of arguments
if len(sys.argv) != 4:
    print("Usage: python program.py num1 operator num2")

else:
    a = float(sys.argv[1])
    op = sys.argv[2]
    b = float(sys.argv[3])

    if op == "+":
        print("Result:", a + b)

    elif op == "-":
        print("Result:", a - b)

    elif op == "*":
        print("Result:", a * b)

    elif op == "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero.")

    else:
        print("Invalid operator.")