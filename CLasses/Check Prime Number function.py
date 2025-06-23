# Write a function is_prime(n) that returns True if n is a prime number.
import pdb
def is_prime(n):
    pdb.set_trace() # print n to debug line by line.
    count = 0
    for i in range(1,n+1):
        if n % i == 0 : # check how many factors are there for 'n' number by loop
            count += 1
    if count == 2: # if it is a prime number then it has exactly 2 factors.
        return True
    else:
        return False
print(is_prime(int(input("Enter the Number = "))))

