# Given a list of tuples, use sorted() with lambda to sort the tuples by their second element.



def sorted_list_of_tuples(num):
           return sorted(num,key = lambda x : x[1])
#raw_input = input("Enter numbers for tuples (e.g., 1 2 3 4 for two tuples): ").split()
#print(len(raw_input))
# Convert input into tuples of two integers each
#user_input = [tuple(map(int, raw_input[i:i+2])) for i in range(0, len(raw_input), 2)]
user_input = list(map(int,input("Enter the Numbers = ").split()))
List = []
if len(user_input) % 2 != 0 :
    print("Enter Only Even Number of length to compare !")
else:
    for i in range(0, len(user_input), 2):
        elements = (user_input[i], user_input[i + 1])
        List.append(elements)
    print(sorted_list_of_tuples(List))





