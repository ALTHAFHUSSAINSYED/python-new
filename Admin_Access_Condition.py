# Check whether the persons are eligible for admin level access or not.
person = str(input("Enter the Person Name : "))
if person == "John" or person == "JOHN" or person == "smith" or person == "SMITH" :
    print("Admin Access Approved for",person)
else :
    print("Admin Access not Approved for",person)
