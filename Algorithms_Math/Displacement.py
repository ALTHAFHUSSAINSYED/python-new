'''
CONCEPT: Physics Displacement | Formula: s = (v²-u²)/2a
ANALOGY: How far car traveled while accelerating
V=final speed, U=initial speed, A=acceleration
'''
# Formula of Displacement
V = int(input("Enter the value of V ="))  # Final velocity (m/s)
U = int(input("Enter the value of U ="))  # Initial velocity (m/s)
A = int(input("Enter the value of A ="))  # Acceleration (m/s²)
Displacement = (V**2 - U**2) / (2 * A)  # Distance traveled (meters)
# Derived from: v² = u² + 2as → s = (v²-u²)/2a
print ("Total Displacement =", Displacement)  # Distance in meters
