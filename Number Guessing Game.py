import random
Number = random.randint(1, 100)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
attempts = 0
while True:
    guess = input("Make a guess: ")
    attempts += 1
    if not guess.isdigit():
        print("Please enter a valid number.")
        continue
    guess = int(guess)
    if guess < 1 or guess > 100:
        print("Your guess is out of bounds. Please guess a number between 1 and 100.")
        continue
    if guess < Number:
        print("Too low.")
    elif guess > Number:
        print("Too high.")
    else:
        print(f"Congratulations! You've guessed the number {Number} in {attempts} attempts.")
        break
    if attempts >= 10:
        print(f"Sorry, you've used all your attempts. The number was {Number}.")
        break
    