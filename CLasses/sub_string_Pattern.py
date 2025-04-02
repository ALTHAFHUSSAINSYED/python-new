'''
#Write a Program to print a substrings in expected pattern of N rows where N is the length of String.
word = 'python'
count = 1
while count <= len(word) :
    print(word[:count])
    count += 1
'''

word1 = input("Enter the Word = ")
for item in range(1,len(word1)+1):
    print(word1[:item])