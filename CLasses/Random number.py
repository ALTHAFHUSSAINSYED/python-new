'''

6. Number Guessing Game
•	Random number generation
•	Hints for too high/low
•	Attempt counter
Step by step functionalities
1.	Generate a random number.
2.	Ask the user to guess.
3.	Provide feedback (too low, too high, correct).
4.	Count the attempts.
5.	End the game on a correct guess.
Note : Add GUI Tkinter
'''

import tkinter as tk
import random

random_number = random.randint(1,100)
attempts = 0


def num_guessing_game():

    global attempts
    guessing_number = entry.get()
    if not guessing_number.isdigit():
        output.config(text = "Please Enter the Numbers only !")
        return
    guessing_number = int(guessing_number)
    attempts +=1

    if guessing_number ==  random_number :
        output.config(text = f"Correct guess !, you guessed the number in {attempts} attempts.")
        Entry.config(state = "disabled")
    elif guessing_number < random_number :
        output.config(text = "Too Low Value,Try Again !")
    else:
        output.config(text = "Too High Value,Try Again !")

# GUI setup
root = tk.Tk()
root.title("NUMBER GUESSING GAME")
root.title("NUMBER GUESSING GAME")

# Labels & input Entry
tk.Label(root, text="Enter the Guessing Number below !").pack()
entry = tk.Entry(root)
entry.pack()

# Button
Entry = tk.Button(root, text="Guess", command=num_guessing_game)
Entry.pack()

# output result display label
output = tk.Label(root, text="")
output.pack()

root.mainloop()






































