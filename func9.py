import math  
def volume(radius):
    return (4/3) * math.pi * radius**3

r = float(input("Enter radius: "))
print("Volume of the sphere:", volume(r))
