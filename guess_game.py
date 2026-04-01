import random

number_to_guess = random.randint(1,100)
attempts = 0

print("Welcome to Hafsa's Guessing Game!")
print("I'm thinking of a a number between 1 and 100")

while True:
    guess = input("Enter your guess: ")

    #make sure the input is a number
    if not guess.isdigit():
        print("Please enter a valid number.")
        continue

    guess = int(guess) #converts the guess/input into a number
    attempts += 1

    if guess < number_to_guess:
        print("Too low!")
    elif guess > number_to_guess: 
        print("Too high!")
    else:
        print(f"Correct! You guess it in {attempts} tries.")
        break 