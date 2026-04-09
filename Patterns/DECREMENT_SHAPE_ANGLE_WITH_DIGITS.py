"""
CONCEPT: Decrementing Number Pattern (Inverted Triangle)
Creates an inverted right-angled triangle with decreasing numbers displayed in each row.
Think of a countdown pattern where both the number and the count decrease together.

ANALOGY: Like a countdown calendar where each day you remove one number - Day 4 shows "4 4 4 4",
Day 3 shows "3 3 3", Day 2 shows "2 2", Day 1 shows "1", then nothing.

EXAMPLE: For num=4, output:
4 4 4 4 
3 3 3 
2 2 
1 

"""

num = 4  # Starting number (height of pattern)
count =num  # Initialize counter to num (4)
for i in range(num+1):  # Loop 5 times (0 to 4)
    print((str(count) + " ") * (num - i))  # Print count repeated (num-i) times: 4 times, 3 times, 2, 1, 0
    count -= 1  # Decrement the number being displayed: 4 → 3 → 2 → 1 → 0