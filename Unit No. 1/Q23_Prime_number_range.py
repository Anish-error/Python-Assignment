start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

count = 0

for num in range(start, end + 1):

    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)
        count = count + 1

print("Total Prime Numbers:", count)