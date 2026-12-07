# Calculating area of a triangle
base = int(input("Enter base: "))
height = int(input("Enter height: "))
area_of_a_triangle = 0.5 * base * height
print("Area of a triangle is", area_of_a_triangle)

# Calculating perimeter of a triangle
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))
perimeter_of_a_triangle = a + b + c
print("Perimeter of a triangle is", perimeter_of_a_triangle)

# Calculating area and perimeter of a rectangle
length = int(input("Enter length: "))
width = int(input("Enter width: "))
area_of_a_rectangle = length * width
perimeter_of_a_rectangle = 2 * (length + width)
print("Area of a rectangle is", area_of_a_rectangle)
print("Perimeter of a rectangle is", perimeter_of_a_rectangle)

# Calculating area and circumference of a circle
radius = int(input("Enter radius: "))
pi = 3.14
area_of_a_circle = pi * radius**2
circumference_of_a_circle = 2 * pi * radius
print("Area of a Circle: ", area_of_a_circle)
print("Circumference of a Circle: ", circumference_of_a_circle)
