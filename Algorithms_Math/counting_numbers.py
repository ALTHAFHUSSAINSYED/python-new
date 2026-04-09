'''
CONCEPT: Count Digits in Number
ANALOGY: Counting bills in wallet - each digit is like a bill
'''
#Counting Number of digits in a number.
number = int(input("Enter the Number : "))  # Get number to analyze
length=len(str(number))  # Convert to string and get length
# str(456) = "456", len("456") = 3
initial_num = number  # Save original for display
count = 0  # Digit counter
while count <= length-1 :  # Loop until all digits counted
      number = number // 10  # Remove last digit
      count = count+1  # Increment counter

print(initial_num,"Total count of digits = ",count)  # Display result
# Example: 456 has 3 digits
