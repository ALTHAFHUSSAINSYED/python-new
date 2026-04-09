'''
CONCEPT: Appending Data to Files
=================================
ANALOGY: Think of append mode like adding new entries to a diary:
- "a+" mode = Opening diary to add new entry without erasing old ones
- file.write() = Writing new entry at the end
- file.seek(0) = Flipping back to first page to read everything
- Existing content is preserved, new content added at end

Append mode benefits:
- Preserves existing data (doesn't overwrite)
- Adds new data to end of file
- Creates file if it doesn't exist
- Perfect for logs, diaries, accumulating data
'''

'''
Q4. Append Data to a File
Write a Python program to:
Open sample.txt in append mode.
Add the line:
This line is added using append mode.
Then read and display the updated content of the file.
'''

with open("sample.txt","a+") as file:  # Open file in append+read mode
    # "a+" = append mode (adds to end) + read capability
    # Preserves existing content, adds new content at end
    # Creates file if doesn't exist
    # ANALOGY: Opening diary to add today's entry without erasing yesterday's entries
    
    file.write("This line is added using append mode.")  # Write new content to end of file
    # Content appended to END without overwriting existing text
    # Cursor positioned at end after writing
    # ANALOGY: Writing new diary entry at bottom of page
    
    file.seek(0)  # Move cursor to beginning of file (position 0)
    # Necessary to read from start (cursor is at end after write)
    # ANALOGY: Flipping back to first page of diary to read all entries
    
    print(file.read())  # Read and print entire file content (old + new)
    # Displays original content + newly appended line
    # ANALOGY: Reading entire diary from first entry to latest entry