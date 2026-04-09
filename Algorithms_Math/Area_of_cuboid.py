'''
CONCEPT: Cuboid Surface Area | Formula: 2(lh + lb + bh)
ANALOGY: Gift wrapping paper needed for a box
'''
# To Find the area of cuboid formula is 2 * ( length * height + length * breadth + breath * height )
length = int(input("Enter the length = "))  # Box length dimension
breadth = int(input("Enter the breadth = "))  # Box width dimension
height = int(input("Enter the height = "))  # Box height dimension
Area_of_cuboid = 2 * (length * height + length * breadth + breadth * height)  # Total surface area
# 2× because opposite faces are equal (6 faces, 3 pairs)
print("Area of cuboid is = ",Area_of_cuboid)  # Square units
