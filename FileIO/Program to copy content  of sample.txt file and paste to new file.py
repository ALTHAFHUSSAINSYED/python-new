'''
CONCEPT: Copying File Content
==============================
ANALOGY: Think of copying files like photocopying a document:
- Read source file = Scanning original document
- Write to destination = Printing photocopy
- Result: Two identical files (original + copy)

Two approaches demonstrated:
1. Automated: shutil.copy() - One-line file copy
2. Manual: Read source + Write destination - More control

Benefits of manual approach:
- More control over process
- Can modify content during copy
- Understand how copying works internally
'''

'''
Q5. Copy File Content
Write a Python program to:
Read the content of sample.txt.
Write the content into a new file called copy.txt.

shutil	      Copy, move, delete folders	    N/A	       Bulk file ops
'''
#automate using shutil module
#import shutil  # Import shutil for high-level file operations
#shutil.copy("sample.txt","copy.txt")  # One-line file copy
# shutil.copy(source, destination) - copies file with metadata
# ANALOGY: Using photocopy machine - press button and done!

#manual way of copying files
with open("sample.txt","r") as src, open("copy2.txt","w+") as dst:
    # Open TWO files simultaneously using multiple context managers
    # src = source file in read mode ("r")
    # dst = destination file in write+read mode ("w+")
    # ANALOGY: Holding original document in left hand, blank paper in right hand
    
    dst.write(src.read())  # Read all content from source, write to destination
    # src.read() reads entire source file
    # dst.write() writes content to destination file
    # ANALOGY: Reading original and writing copy word-by-word
    
    dst.seek(0)  # Move cursor to beginning of destination file
    # Allows reading the newly written content
    # ANALOGY: Going back to start of copied document to verify
    
    print(dst.read())  # Read and print destination file to verify copy
    # Displays copied content from copy2.txt
    # ANALOGY: Reading photocopy to confirm it matches original






