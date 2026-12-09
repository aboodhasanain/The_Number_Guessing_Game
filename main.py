import art
import random

#print(art.logo)
print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.")
difficulty_level = input("Choose a difficulty. Type 'easy' or 'hard': ")

#added level of the game, number to be gussed:
num_of_attempts = 10
num_to_be_guessed = random.randint(1,100)

def game_easy_or_hard(level):
    global num_of_attempts
    if level == "easy":
        print(f"you have {num_of_attempts} attempts remaining to guess the number.")
        while num_of_attempts > 0:
            guess = int(input("Make a guess: "))
            if num_of_attempts == 1 and guess != num_to_be_guessed:
                print("You've run out of guesses. Refresh the page to run again.")
                break
            elif guess != num_to_be_guessed and guess < num_to_be_guessed:
                print("Too low.\nGuess again.")
                num_of_attempts = num_of_attempts - 1
                print(f"You have {num_of_attempts} attemps remaining to guess the number.")
            elif guess != num_to_be_guessed and guess > num_to_be_guessed:
                print("Too high.\nGuess again.")
                num_of_attempts = num_of_attempts - 1
                print(f"You have {num_of_attempts} attemps remaining to guess the number.")
            elif guess == num_to_be_guessed:
                print(f"WOWW, well done you gussed {guess} and the hidden num is {num_to_be_guessed}")
                break
            elif guess != num_to_be_guessed and num_of_attempts < 1:
                print("You've run out of guesses. Refresh the page to run again.")
            

print(num_to_be_guessed)
game_easy_or_hard(difficulty_level)
                


