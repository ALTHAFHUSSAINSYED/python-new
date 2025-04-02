#Reverse a Number
Number = int(input("Enter the Number = "))
m = Number
rev = 0
while  Number > 0 :
    r = Number % 10
    Number = Number // 10
    rev = rev * 10 + r

if m == rev :
     print("Number is a Palindrome")
else :
      print("Not a Palindrome")
