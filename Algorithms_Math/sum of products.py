'''
CONCEPT: Sum of Digits (Product name misleading - actually sums digits)
ANALOGY: Adding value of each bill in wallet to get total money
'''
# sum of the digits in a given number
n = int(input("Enter the Number = "))  # Get number (e.g., 456)
sum = 0  # Initialize sum
while n > 0 :  # Loop until all digits extracted
    r = n % 10  # Get last digit (456 % 10 = 6)
    n = n // 10  # Remove last digit (456 // 10 = 45)
    sum = sum+r  # Add digit to sum

print(" Sum of the digits is = ",sum)  # Display total
# Example: 456 → 4+5+6 = 15
