# Number Guessing Game.
# GOAL: The computer secretly picks a number from 1 to 100.
# You keep guessing,and ittells you Too High or Too low until you get it right.
import random
secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 6
won = False
print("The Best lucky number.")
print(f"you have {max_attempts} tries")
while attempts < max_attempts:
    try:
        guess = int(input("Your guess:"))
    except ValueError:
        print("The guess good")
    else:
        attempts = attempts + 1
        if guess < secret_number:
            print("Too low")
        elif guess > secret_number:
            print("Too high")
        else:
            print(f"We have {attempts} tries.")
            won = True
            break
        if not won:
            print(f"The guess wouldn't be {secret_number}")