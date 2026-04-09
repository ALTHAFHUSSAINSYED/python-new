"""
CONCEPT: Number Guessing Game with GUI (Tkinter + Random)
Full-featured guessing game with graphical interface, attempt tracking, and dynamic feedback.
Think of a complete desktop game application with professional UI.

ANALOGY: Like a mobile game app - visual interface, interactive buttons, real-time feedback,
and game state management (tracking attempts, disabling input after win).

FEATURES:
- Random number generation (1-100)
- Input validation (numbers only)
- Dynamic feedback (Too Low/Too High/Correct)
- Attempt counter
- Auto-disable input after correct guess

GAME FLOW:
1. Computer generates random number (1-100)
2. User enters guess in text box
3. Click "Guess" button
4. See feedback and attempt count
5. Game ends when correct number guessed
"""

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

import tkinter as tk  # Import tkinter for GUI components
import random  # Import random for number generation

random_number = random.randint(1,100)  # Generate secret number between 1-100 (game's target)
attempts = 0  # Initialize attempt counter (tracks how many guesses)


def num_guessing_game():  # Main game logic function (called when "Guess" button clicked)

    global attempts  # Access global attempts variable to modify it
    guessing_number = entry.get()  # Get user input from text entry box
    if not guessing_number.isdigit():  # Validate input is numeric
        output.config(text = "Please Enter the Numbers only !")  # Show error for non-numeric input
        return  # Exit function early (don't process invalid input)
    guessing_number = int(guessing_number)  # Convert validated string to integer
    attempts +=1  # Increment attempt counter (one more guess made)

    if guessing_number ==  random_number :  # Check if guess is correct
        output.config(text = f"Correct guess !, you guessed the number in {attempts} attempts.")  # Victory message with attempt count
        Entry.config(state = "disabled")  # Disable "Guess" button (game over, no more guesses)
    elif guessing_number < random_number :  # Guess is too low
        output.config(text = "Too Low Value,Try Again !")  # Give "higher" hint
    else:  # Guess is too high (only remaining case)
        output.config(text = "Too High Value,Try Again !")  # Give "lower" hint

# GUI setup
root = tk.Tk()  # Create main application window
root.title("NUMBER GUESSING GAME")  # Set window title (appears in title bar)
root.title("NUMBER GUESSING GAME")  # Duplicate line (redundant)

# Labels & input Entry
tk.Label(root, text="Enter the Guessing Number below !").pack()  # Create and pack instruction label
entry = tk.Entry(root)  # Create text entry box for user input
entry.pack()  # Add entry box to window

# Button
Entry = tk.Button(root, text="Guess", command=num_guessing_game)  # Create button that calls game function when clicked
Entry.pack()  # Add button to window

# output result display label
output = tk.Label(root, text="")  # Create empty label for game feedback (initially blank)
output.pack()  # Add output label to window

root.mainloop()  # Start GUI event loop (keeps window open and responsive)






































