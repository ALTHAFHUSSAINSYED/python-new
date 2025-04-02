# Check if a student passed or failed based on taking 3 subjects marks.
english_sub = int(input("Marks obtained in English = "))
math_sub = int(input("Marks obtained in Math = "))
science_sub = int(input("Marks obtained in Science = "))
if  35 <= english_sub <= 100 and 35 <=  math_sub <= 100 and 35 <= science_sub <= 100 :
    print ("Passed")
else :
    print ("Failed")