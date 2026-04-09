'''
CONCEPT: Average of First N Natural Numbers | Formula: Average = Sum/N
ANALOGY: Finding average test score by adding all scores and dividing by number of tests
'''
'''
Write a program that reads a number n and prints the average of N numbers from 1.
Input
The input will be a single line containing an integer representing N .
Output
The output should be a single line containing a float that is the
average of N numbers from 1.
'''

num = int(input("Enter the Number = "))  # Get N (how many numbers to average)
count = 0  # Sum accumulator
for i in range(1,num+1) :  # Loop from 1 to N
    print(i)  # Display each number
    count += i  # Add to sum (count = count + i)
    # Calculating: 1+2+3+...+N
print("Average = ",count/num)  # Total sum divided by N
# Example: N=5 → Sum=1+2+3+4+5=15 → Average=15/5=3.0