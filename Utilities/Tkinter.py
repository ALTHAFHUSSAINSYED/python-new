"""
CONCEPT: Tkinter GUI Basics - Simple Greeting Application
Demonstrates creating a basic graphical user interface using Python's Tkinter library.
Think of building a simple desktop application with buttons, text boxes, and labels.

ANALOGY: Like building with LEGO blocks - Tkinter provides pre-made UI components (buttons,
labels, text boxes) that you assemble into a working application interface.

COMPONENTS USED:
- tk.Tk() → Main window (root)
- tk.Frame() → Container for organizing widgets
- tk.Label() → Display text
- tk.Entry() → Text input box
- tk.Button() → Clickable button with command
"""

import tkinter as tk  # Import tkinter library for GUI creation
'''
# BASIC EXAMPLE (commented out - simple label display)
root = tk.Tk()  # Create main window
label = tk.Label(root, text= "HELLO, TKINTER !")  # Create label widget
label.place()  # Place label in window (deprecated method)
root.mainloop()  # Start GUI event loop (window stays open)
'''

def on_click():  # Callback function when button is clicked
    label.config(text=f"{entry.get()}")  # Update label text with entry box content
    # entry.get() retrieves text from input box, label.config() modifies label text

root = tk.Tk()  # Create main application window
root.title("Simple GUI")  # Set window title bar text

frame1 = tk.Frame(root)  # Create first frame container for grouping widgets
frame1.pack(pady=10)  # Pack frame into window with 10 pixels vertical padding

label = tk.Label(frame1,text ="Welcome")  # Create label with "Welcome" text
label.pack()  # Add label to frame1

entry = tk.Entry(frame1)  # Create text entry box for user input
entry.pack()  # Add entry box to frame1

frame2 = tk.Frame(root)  # Create second frame for button (separate section)
frame2.pack(pady=10)  # Pack frame2 with vertical padding

button = tk.Button(frame2,text="Greet", command=on_click)  # Create button that calls on_click() when pressed
button.pack()  # Add button to frame2

root.mainloop()  # Start event loop - keeps window open and responsive to user actions

