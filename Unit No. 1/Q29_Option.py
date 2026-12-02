#Write a Python program to create a menu-driven mathematical application with 
# options to check Prime, Palindrome, Armstrong, Factorial, Fibonacci Series,
#  and Exit. The menu should be displayed repeatedly until the user selects Exit.

while True:
    print("\n----- MENU -----")
    print("1. Prime")
    print("2. Palindrome")
    print("3. Armstrong")
    print("4. Factorial")
    print("5. Fibonacci Series")
    print("6. Exit")

    choice = int(input("Enter your choice: "))
    
    #Prime Number Code
    if choice == 1:
        num = int(input("Enter number: "))
        for i in range(2, num):
            if num % i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")
    #PalinDrome Number Code
    elif choice == 2:
        num = int(input("Enter number: "))
        original = num
        reverse = 0

        while num > 0:
            digit = num % 10
            reverse = reverse * 10 + digit
            num = num // 10

        if original == reverse:
            print("Palindrome")
        else:
            print("Not Palindrome")
    # ArmStromg Number Code
    elif choice == 3:
        num = int(input("Enter number: "))
        original = num
        sum = 0

        while num > 0:
            digit = num % 10
            sum = sum + digit ** 3
            num = num // 10

        if original == sum:
            print("Armstrong")
        else:
            print("Not Armstrong")
    #Factorial Number Code
    elif choice == 4:
        num = int(input("Enter number: "))
        fact = 1

        for i in range(1, num + 1):
            fact = fact * i

        print("Factorial =", fact)
    #Fibonacci Series
    elif choice == 5:
        n = int(input("Enter number of terms: "))

        a = 0
        b = 1

        for i in range(n):
            print(a, end=" ")
            a, b = b, a + b

        print()

    elif choice == 6:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")