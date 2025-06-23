import os
import time
attempt = 0
while attempt < 5:
    attempt += 1
    if attempt == 1 and not os.path.exists("TestFolder"):
        user_prompt = input("Enter the command to create Folder = ")
        if user_prompt.lower() == "create":
            print("TestFolder is creating...")
            time.sleep(1)
            os.mkdir("TestFolder")
            print("TestFolder was created successfully.!")
        else:
            print("Enter the correct command.!")
            attempt = 0

    if attempt == 2 and os.path.exists("TestFolder"):
        user_prompt = input("Enter the command to rename the Folder = ")
        if user_prompt.lower() == "rename":
            print("TestFolder was renaming as MyFolder...")
            time.sleep(1)
            os.rename("TestFolder", "MyFolder")
        else:
            print("Enter the correct command.!")
            attempt = 1

    if attempt == 3 and os.path.exists("MyFolder"):
        user_prompt = input("Enter the command to delete the folder = ")
        if user_prompt.lower() == "delete":
            print("MyFolder is deleting...")
            time.sleep(1)
            os.rmdir("MyFolder")
            print("MyFolder is deleted successfully")
        else:
          print("Enter the correct command.!")
          attempt = 2

    if attempt == 4 and not os.path.exists("MyFolder"):
        user_prompt = input("Enter the command to check whether the Folder was deleted or not  = ")
        if user_prompt.lower() == "confirm":
          print("checking....")
          time.sleep(1)
          print("confirmed : MyFolder was already deleted.!")
        else:
          print("Enter the correct command.!")
          attempt = 3





