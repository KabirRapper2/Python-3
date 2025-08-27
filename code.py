import random
print("WELCOME TO THE NUMBER GUESSING GAME")
number_to_guess = random.randint(1, 10)
attempts = 3
while attempts > 0:
    guess = int(input("Please enter your guess (between 1 and 10): "))
    if guess == number_to_guess:
        print("Congratulations! You guessed the number correctly.")
        break
    attempts -= 1
    elif guess < number_to_guess:
        print("Too low!")
    else:
        print("Too high!")
    if attempts == 0
        print("You Lose. The number was:", number_to_guess)
