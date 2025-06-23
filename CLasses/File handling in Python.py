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
file = open("max.py","w+")
file.write('print("Hello World max3")') # cursor will be at the end of the file
file.seek(0) # with .seek(0),Moves cursor to the start of file.and  return the content(read())
print(file.read()) #returns nothing without .seek(0),because cursor is at the end of the file.
file.close() # open method wil now close file automatically.

# how to read and write a file with open() method with w+.

with open("max2.py","w+") as file1:
    file1.write('print("HEY ALTHAF!")') # with open will automatically close the file
    file1.seek(0)
    print(file1.read())


# how to read and write a file with open() method with ab+.
with open("Max3.py","ab+") as file2:
    file2.write(b'0101010101')
    file2.seek(0)
    print(file2.read())

#how to read  a file with open() method .
with open("SM9.txt", "r", encoding="utf-8",errors="ignore") as file1:
    print(file1.read()) # opens my sm9.txt file.
# encoding = "utf-8" -> uses to encode special characters in files.

# reading content of file line by line by using for loop.
with open("max2.py", "r", ) as file1:
      for file in file1: # opens max2.py file line by line.
        #print(file.strip()) # remove spaces b/w lines
        print("".join(file.split())) # remove spaces b/w lines

# adding new content to existing  file with "a" append and reading it.
with open("max2.py", "a+", ) as file1:
    file1.write("#jbd\n")
    file1.seek(0)
    print(file1.read())
'''
# creating a file using x method.
with open("x.py", "x+", ) as file1:
    file1.write("#jbd\n")
    file1.seek(0)
    print(file1.read())
