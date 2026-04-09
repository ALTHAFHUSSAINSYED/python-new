'''
CONCEPT: Interactive Folder Management with OS Module
======================================================
ANALOGY: Think of this program like a voice-controlled file manager:
- User gives voice commands ("create", "rename", "delete")
- Program executes file operations based on commands
- Shows progress with delays (simulating processing time)
- Validates each step before proceeding

This demonstrates:
- os module for folder operations (mkdir, rename, rmdir)
- User input validation
- Step-by-step guided workflow
- Error handling with try-except
- os.path.exists() to check folder status
'''

'''
Topic: Python Modules (os, random, math)
Question 2:
Write a program that uses the os module to:
Create a new folder called TestFolder.
Rename it to MyFolder.
Then remove the folder.
'''

import os  # Import os module for operating system operations
import time  # Import time module for delays (sleep)

attempt = 0  # Counter to track which step user is on
# ANALOGY: Step counter in a wizard/setup program

try:  # Try block to handle potential errors gracefully
   while attempt < 5:  # Loop through steps (max 5 to prevent infinite loop)
    attempt += 1  # Move to next step
    print(f"Attempt {attempt}")  # Show current step number

    # STEP 1: Create folder
    if attempt == 1 and not os.path.exists("TestFolder"):
        # Check if on step 1 AND TestFolder doesn't exist yet
        # os.path.exists() returns True if folder/file exists, False otherwise
        # ANALOGY: Checking if folder is already there before creating
        
        user_prompt = input("Enter the command to create folder = ")  # Get user command
        if user_prompt.lower() == "create":  # Check if user entered "create"
            # .lower() converts input to lowercase for case-insensitive comparison
            print("TestFolder is creating....")  # Show progress message
            time.sleep(1)  # Wait 1 second (simulating processing)
            # ANALOGY: Progress bar filling up
            
            os.mkdir("TestFolder")  # Create new folder named "TestFolder"
            # mkdir = make directory
            print("TestFolder was created.")  # Confirmation message
        else:
            print("please Enter the correct command.! ")  # Invalid command
            attempt = 0  # Reset to step 1 (stay on attempt 1 again)
            # Allows user to retry same step

    # STEP 2: Rename folder
    if attempt == 2 and os.path.exists("TestFolder"):
        # Check if on step 2 AND TestFolder exists (ready to rename)
        # ANALOGY: Checking if file exists before renaming it
        
        user_prompt = input("Enter the command to rename folder = ")
        if user_prompt.lower() == "rename":  # Check if user entered "rename"
            print("Renaming 'TestFolder' to 'MyFolder'....")
            time.sleep(1)  # Simulate processing delay
            os.rename("TestFolder", "MyFolder")  # Rename folder
            # os.rename(old_name, new_name)
            # ANALOGY: Right-click → Rename on a folder
            print("TestFolder was renamed to MyFolder.")
        else:
            print("please Enter the correct command.! ")
            attempt = 1  # Go back to attempt 2 (retry rename step)

    # STEP 3: Delete folder
    if attempt == 3 and os.path.exists("MyFolder"):
        # Check if on step 3 AND MyFolder exists (ready to delete)
        
        user_prompt = input("Enter the command to delete folder = ")
        if user_prompt.lower() == "delete":  # Check if user entered "delete"
                print("Deleting 'MyFolder'....")
                time.sleep(1)  # Simulate processing delay
                os.rmdir("MyFolder")  # Remove (delete) empty folder
                # rmdir = remove directory (only works on empty folders)
                # ANALOGY: Moving folder to Recycle Bin
                print("MyFolder was deleted successfully.")
        else:
            print("please Enter the correct command.! ")
            attempt = 2  # Go back to attempt 3 (retry delete step)
            
except PermissionError:  # Catch permission error (folder in use by another program)
    print("❗ Permission denied while deleting 'MyFolder'. Please close any window using the folder and try again.")
    # ANALOGY: "File in use" error when trying to delete open file
    # Occurs when folder is open in File Explorer or being used by program
finally:
    if os.path.exists("MyFolder"):
        while True:
            user_prompt = input("Enter the command to confirm folder deletion = ")
            if user_prompt.lower() == "confirm":
                print("Checking...")
                time.sleep(1)
                print("Confirmed: 'MyFolder' is already deleted!")
                break
            else:
                print("please Enter the correct command.! ")




























