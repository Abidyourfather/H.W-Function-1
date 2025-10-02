def area_circle(radius):   
    area = 3.14159*radius*radius
    return area
radius = int(input("Enter the radius:"))

area = area_circle(radius)
print(area)