'''
CONCEPT: For Loop - Print N Times
==================================
ANALOGY: Think of a for loop like doing jumping jacks. If someone says "do 10 jumping jacks",
you repeat the same action 10 times. Similarly, a for loop repeats code N times.

Loops: Print N Times
Problem: Write a program that reads a number N and prints the number N, N times on N lines.

Input: Single integer N
Output: N lines, each containing the number N

Example: If N = 3
Output:
3
3
3
'''

num = int(input("Enter the Number = "))  # Take user input and convert to integer

for i in range(num):  # Loop from 0 to num-1 (executes num times)
    # range(num) generates: 0, 1, 2, ..., num-1
    # Example: range(5) → 0, 1, 2, 3, 4 (5 iterations)
    print(str(num))  # Print the number num on each line (str() converts int to string)
    # Note: str() conversion is optional here, print() can handle integers directly