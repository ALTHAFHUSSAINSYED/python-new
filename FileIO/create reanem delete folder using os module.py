'''
CONCEPT: Interactive Folder Lifecycle Management
=================================================
ANALOGY: Think of this as a step-by-step tutorial for folder operations:
- Step 1: Create folder (like making new folder on desktop)
- Step 2: Rename folder (like renaming file)
- Step 3: Delete folder (like moving to Recycle Bin)
- Step 4: Confirm deletion (like checking Recycle Bin is empty)

This program guides users through complete folder lifecycle with validation at each step.
'''

import os  # Import os for file system operations
import time  # Import time for delays

attempt = 0  # Step counter (which operation we're on)
# ANALOGY: Page number in instruction manual

while attempt < 5:  # Loop through steps (max 5 steps)
    attempt += 1  # Move to next step
    
    # STEP 1: CREATE FOLDER
    if attempt == 1 and not os.path.exists("TestFolder"):
        # Execute ONLY if on step 1 AND TestFolder doesn't exist
        # not os.path.exists() checks folder is NOT there
        # ANALOGY: Making sure folder doesn't already exist before creating
        
        user_prompt = input("Enter the command to create Folder = ")  # Get user input
        if user_prompt.lower() == "create":  # Validate user entered "create"
            print("TestFolder is creating...")  # Progress message
            time.sleep(1)  # 1-second delay (simulates processing)
            os.mkdir("TestFolder")  # Create folder using os.mkdir()
            # ANALOGY: Right-click on desktop → New → Folder
            print("TestFolder was created successfully.!")  # Success message
        else:
            print("Enter the correct command.!")  # Invalid input
            attempt = 0  # Reset to step 1 to retry
            # Keeps user on same step until correct command entered

    # STEP 2: RENAME FOLDER
    if attempt == 2 and os.path.exists("TestFolder"):
        # Execute ONLY if on step 2 AND TestFolder exists
        # os.path.exists() checks folder is there before renaming
        
        user_prompt = input("Enter the command to rename the Folder = ")
        if user_prompt.lower() == "rename":  # Validate "rename" command
            print("TestFolder was renaming as MyFolder...")
            time.sleep(1)  # Delay for visual feedback
            os.rename("TestFolder", "MyFolder")  # Rename folder
            # os.rename(old_name, new_name)
            # ANALOGY: Clicking on folder name and typing new name
        else:
            print("Enter the correct command.!")
            attempt = 1  # Go back to step 2 to retry

    # STEP 3: DELETE FOLDER
    if attempt == 3 and os.path.exists("MyFolder"):
        # Execute ONLY if on step 3 AND MyFolder exists
        
        user_prompt = input("Enter the command to delete the folder = ")
        if user_prompt.lower() == "delete":  # Validate "delete" command
            print("MyFolder is deleting...")
            time.sleep(1)  # Processing delay
            os.rmdir("MyFolder")  # Remove folder (must be empty)
            # rmdir = remove directory
            # ANALOGY: Dragging folder to Recycle Bin
            print("MyFolder is deleted successfully")
        else:
          print("Enter the correct command.!")
          attempt = 2  # Go back to step 3 to retry

    # STEP 4: CONFIRM DELETION
    if attempt == 4 and not os.path.exists("MyFolder"):
        # Execute ONLY if on step 4 AND MyFolder doesn't exist (was deleted)
        # not os.path.exists() verifies folder is gone
        # ANALOGY: Double-checking Recycle Bin is empty
        
        user_prompt = input("Enter the command to check whether the Folder was deleted or not  = ")
        if user_prompt.lower() == "confirm":  # Validate "confirm" command
          print("checking....")  # Checking message
          time.sleep(1)  # Processing delay
          print("confirmed : MyFolder was already deleted.!")  # Confirmation
          # ANALOGY: Verification that file no longer exists
        else:
          print("Enter the correct command.!")
          attempt = 3  # Go back to step 4 to retry

# Key Concepts:
# 1. os.mkdir() - Create folder
# 2. os.rename() - Rename folder/file
# 3. os.rmdir() - Delete empty folder
# 4. os.path.exists() - Check if file/folder exists
# 5. User input validation at each step
# 6. Step-by-step guided workflow with retry capability





