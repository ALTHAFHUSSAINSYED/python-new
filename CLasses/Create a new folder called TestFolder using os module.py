'''
Topic: Python Modules (os, random, math)
Question 2:
Write a program that uses the os module to:
Create a new folder called TestFolder.
Rename it to MyFolder.
Then remove the folder.
'''

import os
import time

attempt = 0
try:
   while attempt < 5:
    attempt += 1
    print(f"Attempt {attempt}")

    if attempt == 1 and not os.path.exists("TestFolder"):
        user_prompt = input("Enter the command to create folder = ")
        if user_prompt.lower() == "create":
            print("TestFolder is creating....")
            time.sleep(1)
            os.mkdir("TestFolder")
            print("TestFolder was created.")
        else:
            print("please Enter the correct command.! ")
            attempt = 0 # stay on attempt 1 again

    if attempt == 2 and os.path.exists("TestFolder"):
        user_prompt = input("Enter the command to rename folder = ")
        if user_prompt.lower() == "rename":
            print("Renaming 'TestFolder' to 'MyFolder'....")
            time.sleep(1)
            os.rename("TestFolder", "MyFolder")
            print("TestFolder was renamed to MyFolder.")
        else:
            print("please Enter the correct command.! ")
            attempt = 1 # stay on attempt 2 again

    if attempt == 3 and os.path.exists("MyFolder"):
        user_prompt = input("Enter the command to delete folder = ")
        if user_prompt.lower() == "delete":
                print("Deleting 'MyFolder'....")
                time.sleep(1)
                os.rmdir("MyFolder")
                print("MyFolder was deleted successfully.")
        else:
            print("please Enter the correct command.! ")
            attempt = 2  # stay on attempt 3 again
except PermissionError:
    print("❗ Permission denied while deleting 'MyFolder'. Please close any window using the folder and try again.")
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




























