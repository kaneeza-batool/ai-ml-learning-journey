# Day 3 Exercises - Geometry

# 4. Prompt the user to enter base and height of a triangle and calculate its area (area = 0.5 x b x h)
base = int(input("Enter base: "))
height = int(input("Enter height: "))
area_of_a_triangle = 0.5 * base * height
print("Area of a triangle is", area_of_a_triangle)  # 6.0 for base 3, height 4

# 5. Prompt the user to enter side a, side b and side c of a triangle and calculate its perimeter (perimeter = a + b + c)
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))
perimeter_of_a_triangle = a + b + c
print("Perimeter of a triangle is", perimeter_of_a_triangle)  # 12 for sides 3, 4, 5

# 6. Get length and width of a rectangle and calculate its area (length x width) and perimeter (2 x (length + width))
length = int(input("Enter length: "))
width = int(input("Enter width: "))
area_of_a_rectangle = length * width
perimeter_of_a_rectangle = 2 * (length + width)
print("Area of a rectangle is", area_of_a_rectangle)  # 200 for 10 x 20
print("Perimeter of a rectangle is", perimeter_of_a_rectangle)  # 60 for 10 x 20

# 7. Get radius of a circle and calculate its area (pi x r x r) and circumference (2 x pi x r), where pi = 3.14
radius = int(input("Enter radius: "))
pi = 3.14
area_of_a_circle = pi * radius**2
circumference_of_a_circle = 2 * pi * radius
print("Area of a Circle: ", area_of_a_circle)  # 314.0 for radius 10
print("Circumference of a Circle: ", circumference_of_a_circle)  # 62.800000000000004 for radius 10
