'''
CONCEPT: Binary Operations and Bit Manipulation
================================================
ANALOGY: Think of binary as computer's language - everything is 0s and 1s (like light switches).
XOR (^) is like an "exclusive or" switch - only ON when inputs are different.

This demonstrates binary conversion and bitwise operations.
'''

a = 8  # Decimal number 8
x=6  # Decimal number 6

print(format(a,'b'))  # Convert 8 to binary: '1000' (8 = 2^3)
# format(number, 'b') converts decimal to binary string

print(format(x,'b'))  # Convert 6 to binary: '110' (6 = 4+2 = 2^2 + 2^1)

print(a ^ x)  # XOR (exclusive OR) bitwise operation: 8 ^ 6 = 14
# Binary: 1000 ^ 0110 = 1110 (14 in decimal)
# XOR returns 1 when bits are different, 0 when same

print(a and x)  # Logical AND: returns last value if both are truthy → 6
# Both 8 and 6 are non-zero (truthy), so returns 6

print(a or x)  # Logical OR: returns first truthy value → 8
# 8 is truthy, so returns 8 immediately

print(a.bit_length())  # Number of bits needed to represent 8: 4 bits
# 8 in binary is 1000 → needs 4 bits

print(bin(a))  # Convert to binary with '0b' prefix: '0b1000'
# bin() returns binary string with Python's '0b' notation