# Compare the 3 persons ages and find out the elder based on nested elif condition.
john = int(input("Enter the John's Age = "))
smith = int(input("Enter the Smith's Age = "))
ajay = int(input("Enter the Ajay's Age = "))
ravi = int(input("Enter the Ravi's Age = "))
if john > smith and john > ajay  and john > ravi :
    print ("John is Elder")
elif smith > ajay and smith > ravi:
    print ("Smith is Elder")
elif ajay > ravi :
    print ("Ajay is Elder")
elif ravi > ajay :
    print ("Ravi is Elder")
if john == smith and john == ajay and john == ravi :
    print("All have the same Age")