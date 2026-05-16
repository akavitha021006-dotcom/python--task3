import random

number = random.randint(1, 100)

guess = 0

while guess != number:

    guess = int(input("Enter your guess (1-100): "))

    if guess < number:
        print("Too Low")

    elif guess > number:
        print("Too High")

    else:
        print("Correct! You guessed the number")