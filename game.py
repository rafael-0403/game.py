import random

number = random.randint(1, 25)

for i in range(5):
    guess = int(input("Guess a number between 1 and 25: "))

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("Correct! You guessed the right number!")
        break

else:
    print(f"Out of guesses! The correct number was {number}.")