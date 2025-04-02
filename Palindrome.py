# find a number is a palindrome number or not

n = int(input("Enter the number = "))
original_n = n
rev = 0
while n > 0:
  r = n % 10
  n = n // 10
  rev = rev * 10 + r

if original_n == rev :
    print(rev,"is a palindrome number")
else:
    print(rev,"is not a palindrome number")


