# Write a function find_gcd(a, b) that returns the greatest common divisor of two numbers.

#with math built-in function.

import math
def gcd(a,b):
    print(math.gcd(a,b))
gcd(14,21)

def Gcd(a,b):
  if b == 0 :
      return a
  else :
      return Gcd(b,a%b) # if a < b then a%b = a it is a rule. then 24 % 12
print(Gcd(a = int(input("Enter the Number = ")),b=int(input("Enter the Number = "))))
#The second argument b becomes the first argument in the next call.
#The remainder a % b becomes the second argument.
#So yes — we are explicitly telling Python to switch the positions in each recursive call.
