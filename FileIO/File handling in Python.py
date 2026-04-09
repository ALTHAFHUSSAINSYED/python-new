'''
CONCEPT: File Handling in Python
=================================
ANALOGY: Think of file handling like working with a filing cabinet:
- File = A document in the cabinet
- open() = Opening the cabinet drawer
- read() = Reading the document
- write() = Writing on the document
- close() = Closing the drawer
- with open() = Smart drawer that closes automatically

File handling allows you to:
1. Read data from files (input)
2. Write data to files (output)
3. Append data to existing files
4. Create new files
5. Delete/rename files

Why File Handling?
- Persist data beyond program execution
- Store and retrieve large amounts of data
- Share data between programs
- Create logs, configurations, databases
'''

# File handling in Python :
# File is not but a module,Where as File handling means,we can append,read,delete,write
#these kind of operations can be performed on a file by using file handling in Python.
'''

* File Modes : -> In Pyton there are 5 types of classification File modes are there :
1).Read Modes:
Mode	Description	              Example Use Case
"r"	    Read (default mode)	 Opens the file for reading only. If the file does not exist,
                             it raises a FileNotFoundError.
"rb"	Read binary	         Opens the file in binary mode for reading. Useful for non-text
                             files like images.

2).Write Modes:

Mode	Description	              Example Use Case
"w"	     Write	              Opens the file for writing. If the file exists,
                              it overwrites it. If the file doesn't exist, it creates it.
"wb"	Write binary	      Opens the file in binary mode for writing. Similar to "w",
                              but for binary files.
"x"	    Exclusive creation	  Opens the file for writing only if the file does not already
                              exist.If the file exists, it raises a FileExistsError.
"xb"	Exclusive creation    Same as "x", but for binary files.
        (binary)

3).Append Modes:

Mode	Description	              Example Use Case
"a"	     Append	               Opens the file for appending. If the file doesn't exist,
                               it creates it. If the file exists, new data is added to
                               the end of the file without overwriting existing content.
"ab"	Append binary	       Opens the file in binary mode for appending. Useful for
                               binary files.

4).Update Modes (Read and Write Together):
Mode	Description	               Example Use Case
"r+"	Read and Write	        Opens the file for reading and writing. The file must exist.
"rb+"	Read and Write binary	Opens the file for reading and writing in binary mode.
"w+"	Write and Read	        Opens the file for reading and writing. If the file exists,
                                it is overwritten. If it doesn't exist, it creates it.
"wb+"	Write and Read binary	Opens the file for reading and writing in binary mode.
"a+"	Append and Read	        Opens the file for reading and appending. If the file
                                doesn't exist, it creates it.
"ab+"	Append and Read binary	Opens the file for reading and appending in binary mode.

5).Other Modes:
Mode	Description	                 Example Use Case
"t"	    Text mode (default)   	This is the default mode. It can be omitted. It means
                                the file is opened in text mode (as opposed to binary mode).
"b"	    Binary mode	            This mode is used when working with binary files (like
                                images, audio, or other non-text files). Can be combined
                                with other modes like "rb", "wb", etc.

* FILE HANDLING METHODS:

Method	      Use Case	                     Auto Close	   Best For
open()	      Basic read/write	                ❌         All file operations
with open()	  Clean read/write	                ✅	       Safe & clean file handling
os module	  Rename, delete, manage files	    N/A	       File/folder ops
shutil	      Copy, move, delete folders	    N/A	       Bulk file ops
pathlib	      Modern path and file handling	    ✅	       Clean, cross-platform paths
fileinput	  Iterate multiple files	        ✅	       Line-by-line multi-file I/O
tempfile	  Create temp files/folders	        ✅	       Secure, temporary usage


'''
'''
# how to read and write a file ope() method with w+.
file = open("max.py","w+")  # Open file in write+read mode
# "w+" = write mode + read capability
# If file doesn't exist, creates it; if exists, overwrites content
# ANALOGY: Opening blank page to write fresh content

file.write('print("Hello World max3")')  # Write Python code to file
# cursor will be at the end of the file after writing
# ANALOGY: After writing, pen is at end of page

file.seek(0)  # Move cursor to beginning of file (position 0)
# with .seek(0), Moves cursor to the start of file, so read() can return the content
# Without seek(0), read() returns nothing because cursor is at end
# ANALOGY: Moving pen back to start of page to read what you wrote

print(file.read())  # Read and print file contents from current cursor position
# ANALOGY: Reading the document from beginning

file.close()  # Manually close file (open() method doesn't auto-close)
# Important: Always close files opened with open() to free resources
# ANALOGY: Closing filing cabinet drawer manually

# how to read and write a file with open() method with w+.

with open("max2.py","w+") as file1:  # Context manager - automatically closes file
    # with open() automatically closes the file when block ends (even if error occurs)
    # "w+" mode: write + read capability
    # ANALOGY: Smart filing cabinet that auto-closes when you're done
    
    file1.write('print("HEY ALTHAF!")')  # Write Python code to file
    # Cursor at end after writing
    
    file1.seek(0)  # Move cursor to beginning to read content
    # Necessary before read() to get written content
    
    print(file1.read())  # Read and print file contents
    # No need for file1.close() - with statement handles it automatically
# File automatically closed here when exiting with block


# how to read and write a file with open() method with ab+.
with open("Max3.py","ab+") as file2:  # "ab+" = append binary + read mode
    # "a" = append (add to end without overwriting)
    # "b" = binary mode (for non-text files like images)
    # "+" = read capability
    # ANALOGY: Adding notes to end of existing document in binary format
    
    file2.write(b'0101010101')  # Write binary data (b prefix for bytes)
    # Binary data is raw bytes, not text
    # ANALOGY: Writing in machine code instead of human-readable text
    
    file2.seek(0)  # Move cursor to beginning to read all content
    print(file2.read())  # Read and print binary content (shows as bytes)
    # Prints: b'0101010101' (b prefix indicates bytes)

#how to read  a file with open() method .
with open("SM9.txt", "r", encoding="utf-8",errors="ignore") as file1:
    # "r" = read mode (default mode, file must exist)
    # encoding="utf-8" = handle special characters (like émojis, ñ, 中文)
    # errors="ignore" = skip characters that can't be decoded
    # ANALOGY: Reading document with ability to understand foreign characters
    
    print(file1.read())  # Read entire file content and print
    # opens my sm9.txt file and displays all content
# encoding = "utf-8" -> uses to encode special characters in files.

# reading content of file line by line by using for loop.
with open("max2.py", "r", ) as file1:  # Open file in read mode
    # for loop iterates through file line by line (memory efficient for large files)
      for file in file1:  # opens max2.py file line by line
        # Each iteration, 'file' variable holds one line
        # ANALOGY: Reading document sentence by sentence instead of all at once
        
        #print(file.strip())  # strip() removes leading/trailing whitespace and \n
        # ANALOGY: Removing blank margins from each line
        
        print("".join(file.split()))  # Remove ALL spaces (including between words)
        # split() breaks line into words, join() combines without spaces
        # ANALOGY: Removing all spaces from a sentence: "Hello World" → "HelloWorld"

# adding new content to existing  file with "a" append and reading it.
with open("max2.py", "a+", ) as file1:  # "a+" = append + read mode
    # "a" = append (adds to end, doesn't overwrite existing content)
    # "+" = read capability
    # If file doesn't exist, creates it
    # ANALOGY: Adding new entry to diary without erasing old entries
    
    file1.write("#jbd\n")  # Append text with newline character
    # \n = newline (moves cursor to next line)
    # Content added to END of file
    
    file1.seek(0)  # Move cursor to beginning to read all content (old + new)
    print(file1.read())  # Read and print entire file (original content + newly appended)
'''
'''
# creating a file using x method.
with open("x.py", "x+", ) as file1:  # "x+" = exclusive creation + read
    # "x" = creates file ONLY if it doesn't exist
    # If file already exists, raises FileExistsError
    # ANALOGY: Creating brand new file, refusing to overwrite existing one
    
    file1.write("#jbd\n")  # Write content to newly created file
    file1.seek(0)  # Move to beginning to read
    print(file1.read())  # Print content of new file
'''
