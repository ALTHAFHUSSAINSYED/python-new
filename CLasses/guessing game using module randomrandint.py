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
import random
random_number = random.randint(1,100)
while True:
    user_input = int(input("Enter the a random number b/w 1-100 = "))
    if user_input > 100:
        print("Enter the Number b/w 1 to 100 only.")
    elif random_number < user_input:
        print(f"{user_input} is greater than Guessing Number")
    elif random_number > user_input :
        print(f"{user_input} is less than Guessing Number")
    elif user_input == random_number:
        print(f"{user_input} correct guess : won the game!")
        break







