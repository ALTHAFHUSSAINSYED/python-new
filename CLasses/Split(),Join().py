# split() and join() built functions of python.

# -> split() -> is used to split the string word to character and multiple string words
                #to list.

# -> join() -> is used to join individual words in a list.

# example function of program of string conversion to list and reverse list as string words .

def reverse_string_to_list1(sentence):
    words = sentence.split()
    words.reverse()
    new_List = " ".join(words)
    return new_List
user_input = "Hello Team Good Morning"
print(reverse_string_to_list1(user_input))



