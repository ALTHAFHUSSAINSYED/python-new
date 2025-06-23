# Write a function check_even_odd(num) that prints whether the number is even or odd.
def checker(num):
    if num % 2 == 0:
        return  f"{num} is an even number"
    else:
        return f"{num} is an odd number"
print(checker(int(input("Enter the Number = "))))