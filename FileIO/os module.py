'''
CONCEPT: OS Module - Operating System Interface
================================================
ANALOGY: Think of os module as your computer's file manager program:
- os.getcwd() = "Where am I?" (shows current folder location)
- os.listdir() = "What's here?" (lists all files/folders)
- os.mkdir() = "Create new folder" (make directory)
- os.rmdir() = "Delete folder" (remove empty directory)
- os.rename() = "Rename file/folder"
- os.remove() = "Delete file"
- os.path.join() = "Build file path" (combines folder + filename safely)
- os.chdir() = "Go to different folder" (change directory)

The os module provides functions to interact with the operating system:
- Navigate file system
- Create/delete files and folders
- Get file information
- Handle paths across different OS (Windows/Mac/Linux)
'''

# Operating system module.

import os  # Import os module for operating system operations

print(os.getcwd())  # shows the present or current working directory
# getcwd() = Get Current Working Directory
# Returns absolute path of folder where Python script is running
# ANALOGY: Checking "You are here" on a map
# Example output: D:\pycharm-porjects\Python

#print(os.listdir())  # list all the files of the folder
# listdir() returns list of all files and folders in current directory
# ANALOGY: Opening folder to see what's inside

#os.mkdir("Os_test")  # Create new folder named "Os_test"
# mkdir = Make Directory (creates folder in current directory)
# ANALOGY: Creating new folder on desktop

#os.rmdir("Os_test")  # Delete empty folder named "Os_test"
# rmdir = Remove Directory (only works if folder is empty)
# ANALOGY: Deleting empty folder from computer

#os.rename("Os_test","New_Os_test")  # Rename folder from "Os_test" to "New_Os_test"
# rename(old_name, new_name) - renames file or folder
# ANALOGY: Right-click → Rename on a folder

#os.rmdir("New_Os_test")  # Delete the renamed folder

#os.path.join(os.getcwd(),"Pycharm.py")  # Build file path safely
# os.path.join() combines folder path + filename using correct separator (/ or \)
# Works across Windows (uses \) and Unix/Mac (uses /)
# ANALOGY: Building complete address: Street + House Number
# Result: D:\pycharm-porjects\Python\Pycharm.py

#with open(os.path.join(os.getcwd(),"Pycharm.py"),"w") as Pycharm:
    # Create file using path from os.path.join()
    # Opens "Pycharm.py" in current directory for writing
    #Pycharm.write("Hello, How are you")  # Pycharm.py file was created with this content
    # ANALOGY: Creating new document in current folder and writing text

#os.remove("Pycharm.py")  # deletes the files
# remove() deletes a file (not folder - use rmdir for folders)
# ANALOGY: Deleting file by sending to Recycle Bin

#file_path = os.path.join(os.getcwd(),"NEW_F")  # Build path to NEW_F folder
#os.rmdir(file_path)  # Delete NEW_F folder using full path

print(os.chdir("folder_name"))  # change directory "folder_name not exist just used as an
                               # example
# chdir = Change Directory (moves to different folder)
# ANALOGY: Opening different folder to work inside it
# Note: "folder_name" must exist or will raise error


