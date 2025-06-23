#write a function program to print prime numbers from range 1 to 100.
#Write a function find_primes(start, end) that returns a list of prime numbers between start and end.

def print_prime_num(num):
     prime = []
     print(f"The prime Numbers b/w 1 - {num} are : ", end="")
     for n in range(1,num+1):
          count = 0
          for i in range(1,n+1):
               if n % i == 0:
                  count += 1
          if count == 2:
               prime.append(n)
     print(prime)
print_prime_num(int(input("Enter the Number = ")))


