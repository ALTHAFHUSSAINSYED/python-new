'''
CONCEPT: Trapezium Area | Formula: ½(a+b)h
ANALOGY: Average of parallel sides × height = area
'''
# Formula to find the Trapezium Area
A = int(input("Enter the value of a ="))  # First parallel side
B = int(input("Enter the value of b ="))  # Second parallel side
H = int(input("Enter the vlaue of Height ="))  # Perpendicular height
Area_of_Trapezium = 1/2 * (A+B) * H  # Average of parallel sides × height
# Like averaging top and bottom, then multiply by height
print ("Area of Trapezium is =",Area_of_Trapezium)  # Square units
