#Program 2: Area of Circle

import math

def AreaCircle(radius):
    area = math.pi * radius * radius
    print("Area of Circle =", area)

radius = float(input("Enter radius: "))
AreaCircle(radius)