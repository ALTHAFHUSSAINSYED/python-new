# Write a function custom_sort(words) that takes a list of words and returns them sorted by their length.

'''
import pdb
def custom_sort(words):
    #pdb.set_trace()
    n =len(words)
    print(n)
    for i in range(n):
        print(i)
        for j in range(0,n-1-i):
            print(j)
            if len(words[j]) > len(words[j+1]):
                print(len(words[j]) > len(words[j+1]))
                words[j], words[j + 1] = words[j + 1], words[j]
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
#with built-in function.
def Custom_sort(Words):
    list(Words)
    sorted_list =sorted(Words, key=len)
    return sorted_list
print(Custom_sort(input("Enter the Words = ").split()))




