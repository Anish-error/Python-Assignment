import random

# Generate random integers
print("Random Number:", random.randint(1, 100))

# Select random element from list
numbers = [10, 20, 30, 40, 50]

print("Random Element:", random.choice(numbers))

# Shuffle list elements
random.shuffle(numbers)

print("Shuffled List:", numbers)