num = int(input("Enter any number: "))
original = num 
sum = 0 
mul = 1
while (num > 0):
    digit = num % 10
    sum += digit
    mul *= digit
    num = num // 10

print(sum)
print(mul)