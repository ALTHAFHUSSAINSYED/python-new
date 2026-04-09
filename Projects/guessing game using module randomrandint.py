"""
CONCEPT: Number Guessing Game using random.randint()
Interactive game where computer picks random number and user guesses with hints.
Think of a classic guessing game with "higher/lower" feedback until correct guess.

ANALOGY: Like "hot and cold" game - computer thinks of a number, you guess, and it
tells you if you're too high or too low until you find the exact number.

RANDOM MODULE FUNCTIONS:
- random.random() → generates random float between 0.0 and 1.0
- random.randint(a,b) → generates random integer between a and b (inclusive)
- random.choice(list) → randomly selects one item from a list
- random.shuffle(list) → shuffles list items in place (like shuffling cards)

EXAMPLE GAMEPLAY:
Computer picks: 67
User guesses: 50 → "Too Low"
User guesses: 80 → "Too High"
User guesses: 67 → "Correct! You won!"
"""

'''
Question 3:
Write a program using the random module to:
Generate a random number between 1 and 100.
Ask the user to guess the number (like a simple number guessing game).
Give hints like "Too High" or "Too Low" until the user guesses correctly.
'''

'''
different types of random modules ex:
* random.random() -> generates a random float numbers b/w user_defined range
* random.randint() -> generates a random integer numbers b/w user_defined range
* random.choice() -> randomly select item from a lists.  
* random.shuffle() -> shuffling a list like dice.

'''
import random  # Import random module for random number generation
random_number = random.randint(1,100)  # Generate random number between 1 and 100 (computer's secret number)
while True:  # Infinite loop - continues until user guesses correctly
    user_input = int(input("Enter the a random number b/w 1-100 = "))  # Get user's guess
    if user_input > 100:  # Validate input is in range
        print("Enter the Number b/w 1 to 100 only.")  # Prompt for valid range
    elif random_number < user_input:  # User's guess is too high
        print(f"{user_input} is greater than Guessing Number")  # Give "Too High" hint
    elif random_number > user_input :  # User's guess is too low
        print(f"{user_input} is less than Guessing Number")  # Give "Too Low" hint
    elif user_input == random_number:  # User guessed correctly!
        print(f"{user_input} correct guess : won the game!")  # Victory message
        break  # Exit loop - game over







