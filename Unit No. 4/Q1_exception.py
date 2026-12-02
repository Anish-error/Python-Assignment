# 1. Division by Zero
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Division:", a / b)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Enter valid numbers.")

else:
    print("Division successful.")

finally:
    print("Division operation completed.")


# 2. Invalid List Index
try:
    numbers = [10, 20, 30]
    index = int(input("\nEnter list index: "))
    print("Value:", numbers[index])

except IndexError:
    print("Error: Invalid list index.")

except ValueError:
    print("Error: Enter a valid index.")


# 3. Using raise for Age
try:
    age = int(input("\nEnter your age: "))

    if age < 18:
        raise ValueError("Age must be 18 or above.")

    print("You are eligible.")

except ValueError as e:
    print("Error:", e)

finally:
    print("Age checking completed.")