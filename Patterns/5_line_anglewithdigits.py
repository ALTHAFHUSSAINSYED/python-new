"""
CONCEPT: Incrementing Number Triangle (Right-Angled)
Creates a right-angled triangle where each row displays an incrementing number repeated.
Think of stairs where each step is numbered and shows its number multiple times.

ANALOGY: Like climbing stairs numbered 0, 1, 2, 3, etc. - when you reach step 3, you see
"3 3 3" written on it. The higher the step, the more times the number appears.

EXAMPLE: For num=5, output:

0 
1 1 
2 2 2 
3 3 3 3 
4 4 4 4 4 
5 5 5 5 5 5 
"""

num = int(input("Enter the Number = "))  # Get height of triangle from user
count = 0  # Initialize counter starting from 0
for i in range(num+1):  # Loop from 0 to num (num+1 rows total)
    print( (str(count) + " ") * i )  # Print count repeated i times: row 0: empty, row 1: "0", row 2: "1 1", etc.
    count += 1  # Increment the number being displayed: 0 → 1 → 2 → 3 → 4 → 5