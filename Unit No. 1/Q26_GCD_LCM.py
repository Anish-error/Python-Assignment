a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# GCD
gcd = 1
i = 1

while i <= a and i <= b:
    if a % i == 0 and b % i == 0:
        gcd = i
    i = i + 1

# LCM
lcm = (a * b) // gcd

print("GCD =", gcd)
print("LCM =", lcm)