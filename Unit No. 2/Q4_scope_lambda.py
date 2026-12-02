# Global Variable
x = 100

# Function to demonstrate scope and lifetime
def scope_demo():

    # Local Variable
    y = 50

    print("Inside Function:")
    print("Global Variable:", x)
    print("Local Variable:", y)


# Function to modify global variable
def modify_global():
    global x
    x = 200
    print("Modified Global Variable:", x)


# Lambda Functions
square = lambda n: n * n
cube = lambda n: n * n * n
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b


# Main Program
print("Initial Global Variable:", x)

scope_demo()

modify_global()

print("\nAfter Function Execution:")
print("Global Variable:", x)

# Lambda Function Operations
num = int(input("\nEnter a number: "))

print("Square:", square(num))
print("Cube:", cube(num))

a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))

print("Maximum:", maximum(a, b))
print("Addition:", addition(a, b))