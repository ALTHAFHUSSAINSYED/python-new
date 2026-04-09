'''
CONCEPT: Custom Sorting by Word Length
=======================================
ANALOGY: Think of organizing books on a shelf not by title, but by thickness - thinnest
to thickest. This function sorts words by their length (number of characters).

Two approaches:
1. Bubble sort algorithm (manual sorting) - educational
2. Built-in sorted() with key parameter (Pythonic and efficient)
'''

# Write a function custom_sort(words) that takes a list of words and returns them sorted by their length.

# APPROACH 1: Bubble sort algorithm (commented) - manually sorts by comparing lengths
'''
import pdb
def custom_sort(words):
    #pdb.set_trace()  # Debugger for step-by-step inspection
    n =len(words)  # Get number of words
    print(n)
    for i in range(n):  # Outer loop - number of passes
        print(i)
        for j in range(0,n-1-i):  # Inner loop - compare adjacent elements
            print(j)
            if len(words[j]) > len(words[j+1]):  # If current word longer than next
                print(len(words[j]) > len(words[j+1]))
                words[j], words[j + 1] = words[j + 1], words[j]  # Swap them
                # Bubble sort: larger elements "bubble up" to the end
            print(words[j], words[j + 1])
    return words
user_input = input("Enter the Words separated by ',' = ")
#Althaf, Ravi, Rajesh, Rakesh, Raj - > input
#Ravi,Althaf,Rajesh,Rakesh,Raj -> iteration 0 of J loop
#Ravi,Althaf,Rajesh,Raj,Rakesh -> iteration 1 of J loop
#Ravi,Althaf,Raj,Rajesh,Rakesh -> iteration 2 of J loop
#Ravi,Raj,Althaf,Rajesh,Rakesh -> iteration 3 of J loop
#Raj,Ravi,Althaf,Rajesh,Rakesh -> iteration 4 of J loop
words_list = user_input.split()
print(custom_sort(words_list))

'''
# APPROACH 2: Using built-in sorted() with key parameter (best approach!)
#with built-in function.
def Custom_sort(Words):  # Function using Python's built-in sorting
    list(Words)  # Redundant line (doesn't modify anything)
    sorted_list =sorted(Words, key=len)  # Sort by length using len as key function
    # sorted(Words, key=len) sorts the list based on len() function
    # key=len tells sorted() to use length for comparison
    # Example: ["Python", "is", "awesome"] → lengths [6, 2, 7] → ["is", "Python", "awesome"]
    return sorted_list  # Return the sorted list

print(Custom_sort(input("Enter the Words = ").split()))  # Get words and sort them
# Example input: "apple kiwi banana"
# .split() → ["apple", "kiwi", "banana"]
# After sorting: ["kiwi", "apple", "banana"] (lengths: 4, 5, 6)




