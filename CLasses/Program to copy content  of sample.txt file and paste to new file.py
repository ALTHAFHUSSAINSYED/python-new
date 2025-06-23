'''
Q5. Copy File Content
Write a Python program to:
Read the content of sample.txt.
Write the content into a new file called copy.txt.

shutil	      Copy, move, delete folders	    N/A	       Bulk file ops
'''
#automate using shutil module
#import shutil
#shutil.copy("sample.txt","copy.txt")

#manual way of copying files
with open("sample.txt","r") as src, open("copy2.txt","w+") as dst:
    dst.write(src.read())
    dst.seek(0)
    print(dst.read())






