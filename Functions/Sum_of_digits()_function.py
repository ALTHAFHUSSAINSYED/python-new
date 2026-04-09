'''
CONCEPT: Sum of Digits in a Number
===================================
ANALOGY: Think of breaking a number into individual digits and adding them up, like
counting individual coins from your piggy bank. 234 → 2 + 3 + 4 = 9

Three approaches demonstrated:
1. String iteration (simplest)
2. Mathematical extraction using modulo
3. Using *args for multiple numbers
'''

# Write a function sum_of_digits(n) that returns the sum of all digits in a number n.

# APPROACH 1: String iteration (commented)
'''
sum = 0
num = input("Enter the Number = ")  # Get as string "234"
for i in num:  # Loop through each character '2', '3', '4'
    sum += int(i)  # Convert to int and add: 0+2=2, 2+3=5, 5+4=9
print(sum)  # Output: 9

# APPROACH 2: Mathematical extraction (commented)
num = int(input("Enter the Number = "))  # Get as integer 234
sum = 0
while num > 0:  # Loop until all digits extracted
    r = num % 10  # Get last digit: 234%10=4, 23%10=3, 2%10=2
    sum += r  # Add digit to sum
    num = num // 10  # Remove last digit: 234//10=23, 23//10=2, 2//10=0
print(sum)  # Output: 9
'''

# APPROACH 3: Using *args for multiple numbers
def Sum_of_digit(*numbers):  # Accepts variable number of arguments
    for num in numbers:  # Loop through arguments (not really needed here)
        result = sum(numbers)  # sum() adds all arguments
    return f"Sum of the digits of a {numbers} is = {result}"

print(Sum_of_digit(2,3,7))  # Output: "Sum of the digits of a (2, 3, 7) is = 12"



# APPROACH 4: Mathematical extraction without user input
def Sum_of_digits(Num):  # Function using modulo and integer division
    initial_num =Num  # Store original number for display
    Sum = 0  # Initialize sum
    
    while Num > 0 :  # Loop until all digits extracted
        r = Num % 10  # Extract last digit: 2391%10=1, 239%10=9, 23%10=3, 2%10=2
        Sum += r  # Add to sum: 0+1=1, 1+9=10, 10+3=13, 13+2=15
        Num = Num // 10  # Remove last digit: 2391//10=239, 239//10=23, 23//10=2, 2//10=0
        # // is floor division (integer division, no decimals)
    
    return f"Sum of the digits of the Number {initial_num} is = {Sum}"

print(Sum_of_digits(2391))  # Output: "Sum of the digits of the Number 2391 is = 15"


# APPROACH 5: String iteration with user input
def sum_of_digits(num):  # Function taking string input
    sum =0  # Initialize sum
    for i in num:  # Loop through each character in string
        sum += int(i)  # Convert character to integer and add
        # "234" → '2' (int=2), '3' (int=3), '4' (int=4) → sum=9
    return f"Sum of digits of a Number {num} is = {sum}"

print(sum_of_digits(input("Enter the Number = ")))  # Get input and calculate
# Example: Input "1234" → Output: "Sum of digits of a Number 1234 is = 10"

