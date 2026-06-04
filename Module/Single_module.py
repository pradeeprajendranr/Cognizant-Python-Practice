import math as m
def area_of_circle(radius):
    if not isinstance(radius,(int,float)):
        print("Invalid")
        return
    if radius < 0:
        print("Radius cannot be negative")
        return
    area = m.pi * radius ** 2
    return area

r=float(input("Enter the radius of the circle: "))
print(f"The area of the circle is: {area_of_circle(r):.2f}")