num = int(input("Enter any number: "))
count = 0 
smallest = 9
largest = 0

while num > 0:
    digit = num % 10

    count += 1

    if digit > largest:
        largest = digit

    if digit < smallest:
        smallest = digit

    num = num // 10

print("Count: ",count)
print("Largest: ",largest)
print("Smallest: ",smallest)