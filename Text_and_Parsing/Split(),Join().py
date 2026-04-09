"""
CONCEPT: split() and join() - String-to-List and List-to-String Converters
Demonstrates splitting strings into lists and joining lists back into strings.
Think of breaking sentences into words and reassembling words into sentences.

ANALOGY: split() is like cutting a cake into slices, join() is like gluing the slices back together.
If you split "I love Python" by spaces, you get ["I", "love", "Python"]. Joining with spaces
reconstructs the sentence, or you can rearrange slices first (like reversing the order).

EXAMPLE: "Hello Team Good Morning" → split → ["Hello", "Team", "Good", "Morning"]
         → reverse → ["Morning", "Good", "Team", "Hello"] → join → "Morning Good Team Hello"
"""

# split() and join() built functions of python.

# -> split() -> is used to split the string word to character and multiple string words
                #to list.

# -> join() -> is used to join individual words in a list.

# example function of program of string conversion to list and reverse list as string words .

def reverse_string_to_list1(sentence):  # Function to reverse word order in a sentence
    words = sentence.split()  # Split string into list of words using space as delimiter
    # Example: "Hello Team Good Morning" → ["Hello", "Team", "Good", "Morning"]
    words.reverse()  # Reverse the list order in-place: ["Morning", "Good", "Team", "Hello"]
    new_List = " ".join(words)  # Join list elements back into string with space separator
    # Result: "Morning Good Team Hello"
    return new_List  # Return the reversed sentence
user_input = "Hello Team Good Morning"  # Sample input string
print(reverse_string_to_list1(user_input))  # Call function and print result: "Morning Good Team Hello"



