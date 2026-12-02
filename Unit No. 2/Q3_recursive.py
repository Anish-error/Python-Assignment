# Recursive Function to Calculate Factorial

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Recursive Function to Generate Fibonacci Series

def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Main Program

num = int(input("Enter a number for factorial: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial of", num, "is:", factorial(num))


n = int(input("\nEnter number of Fibonacci terms: "))

if n <= 0:
    print("Please enter a positive number.")
else:
    print("Fibonacci Series:")

    for i in range(n):
        print(fibonacci(i), end=" ")