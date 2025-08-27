# ...existing code...
import random

print("WELCOME TO THE NUMBER GUESSING GAME")
number_to_guess = random.randint(1, 10)
attempts = 3

while attempts > 0:
    try:
        guess = int(input("Please enter your guess (between 1 and 10): "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if guess == number_to_guess:
        print("Congratulations! You guessed the number correctly.")
        break
    elif guess < number_to_guess:
        print("Too low!")
    else:
        print("Too high!")

    attempts -= 1
    if attempts == 0:
        print("You Lose. The number was:", number_to_guess)
    else:
        print(f"Attempts remaining: {attempts}")
