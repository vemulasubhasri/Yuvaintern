
import random

# Generate a random number
number = random.randint(1, 10)

# Start the guessing game
guess = 0

while guess != number:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess < number:
        print("Too low! Try again.")

    elif guess > number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed the correct number.")

OUTPUT:

Guess a number between 1 and 10: 3
Too low! Try again.

Guess a number between 1 and 10: 8
Too high! Try again.

Guess a number between 1 and 10: 6
Congratulations! You guessed the correct number.