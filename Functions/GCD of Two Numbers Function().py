'''
CONCEPT: Greatest Common Divisor (GCD) / Highest Common Factor (HCF)
=====================================================================
ANALOGY: GCD is like finding the biggest pizza slice size that divides evenly among
two groups. If you have 12 pizzas and 18 pizzas, the biggest "slice" that divides both
evenly is 6 (12÷6=2, 18÷6=3).

GCD(14, 21) = 7 because 7 is the largest number that divides both 14 and 21 evenly.

Euclidean Algorithm: Keep dividing until remainder is 0. Very efficient!
'''

# Write a function find_gcd(a, b) that returns the greatest common divisor of two numbers.

# APPROACH 1: Using math built-in function (easiest!)
import math

def gcd(a,b):  # Function using built-in math.gcd()
    print(math.gcd(a,b))  # math.gcd() calculates GCD automatically
    # Example: math.gcd(14, 21) = 7

gcd(14,21)  # Output: 7


# APPROACH 2: Euclidean Algorithm using recursion (classic algorithm!)
def Gcd(a,b):  # Recursive function implementing Euclidean algorithm
  if b == 0 :  # BASE CASE: When b becomes 0, a is the GCD
      return a  # Return final GCD
  else :
      return Gcd(b,a%b)  # RECURSIVE CALL: Gcd(new_a, new_b)
      # Key insight: GCD(a, b) = GCD(b, a % b)
      # Example: GCD(48, 18) → GCD(18, 12) → GCD(12, 6) → GCD(6, 0) → 6
      # 
      # Step-by-step for GCD(48, 18):
      # Call 1: Gcd(48, 18) → returns Gcd(18, 48%18) → Gcd(18, 12)
      # Call 2: Gcd(18, 12) → returns Gcd(12, 18%12) → Gcd(12, 6)
      # Call 3: Gcd(12, 6) → returns Gcd(6, 12%6) → Gcd(6, 0)
      # Call 4: Gcd(6, 0) → b==0, so return 6 ✓
      #
      # Important rule: if a < b, then a % b = a
      # Example: 12 % 24 = 12 (remainder when dividing smaller by larger)

print(Gcd(a = int(input("Enter the Number = ")),b=int(input("Enter the Number = "))))
# Example: Input a=48, b=18 → Output: 6

# EXPLANATION OF RECURSION:
# - The second argument 'b' becomes the first argument in the next call
# - The remainder 'a % b' becomes the second argument
# - We are explicitly switching positions in each recursive call
# - Process continues until b becomes 0, then 'a' is the GCD
