def addition(a,b):
    return a + b

def subtraction(a,b):
    return a - b

def multiplication(a,b):
    return a * b

def division(a,b):
    if(b != 0):
        return a / b
    else:
        return "Divide by zero error"

# main function

def calculate(a,b,operation):

    if(operation == "addition"):
        return addition(a,b)

    elif(operation == "subtraction"):
        return subtraction(a,b)

    elif(operation == "multiplication"):
        return multiplication(a,b)

    elif(operation == "division"):
        return division(a,b)

    else:
        return "Invalid Option"

num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))


print(" Result: ",calculate(num1,num2,operation = "addition"))
print("Result: ",calculate(num1, num2,operation= "subtraction"))

print("Result: ",calculate(num1,num2,operation="multiplication"))
print("Result: ",calculate(num1,num2,operation="division"))

print("Result: ",calculate(a = num1,b = num2, operation="addition"))