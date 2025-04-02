# To Find the Quadratic equation there are 2 formulas
# r1 = (-b + math.sqrt * (b ** 2 - 4 * a * c))  /2 * a
# r2 = (-b - math.sqrt * (b ** 2 - 4 * a * c)) / 2 * a
import math
a = int(input("Enter the A value = "))
b = int(input("Enter the B value = "))
c = int(input("Enter the C value = "))
Formula_r1 = (-b + math.sqrt(b**2 - 4 * a * c ))/(2 * a)
Formula_r2 = (-b - math.sqrt(b**2 - 4 * a * c ))/(2 * a)
print (" Roots of Quadratic equation are = ",Formula_r1, Formula_r2 )