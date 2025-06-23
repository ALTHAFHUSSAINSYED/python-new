'''
Write a program that reads a number N and prints a Right
Angled Triangle of N rows using stars ( * ) and pluses ( + ).
The first N - 1 rows contains stars ( * ) and the Nth row
contains pluses ( + ).
Input
The input will be a single line containing an integer representing N .
Output
The output should be N rows containing stars ( * ) and pluses
( + ) as a Right Angled Triangle shown in the sample output.
'''

num = int(input("Enter the Number = "))
for i in range(1,num) :
    print(i)
    print(i * "* ")
    final_count =  i +1
print(final_count * "+ ")

