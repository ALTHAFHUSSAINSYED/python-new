# Write a function reverse_string(s) that returns the reversed string.
def reverse_string(String):
    print(f"Reverse of String is : ",end ="")
    for char in String[::-1]:
        print(char,end = "")
reverse_string(input("Enter the String = "))