number = 50

guess = int(input("Guess the number: "))

while guess != number:

    if guess > number:
        print("Too High!")

    else:
        print("Too Low!")

    guess = int(input("Guess again: "))

print("Correct! You guessed the number.")