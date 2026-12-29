import random

# Number Guessing Game

print("-------------Number Guessing Game-------------")

def get_number(prompt):

    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid number!")
            
# Computer guesses a random number in between 1 and 100
computer_guess = random.randint(1, 100)

# Asking the user to enter a number in between 1 and 100
human_guess = get_number("Enter a number in between 1 and 100: ")

attempts = 1

while computer_guess != human_guess:
    print("Computer guessed higher than your number!" if computer_guess > human_guess else "Computer guessed lower than your number!")
    human_guess = get_number("Guess again: ")
    attempts += 1

print(f"Congratulations! You guessed the number in {attempts} attempts.")