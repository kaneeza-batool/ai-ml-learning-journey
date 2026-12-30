# Day 2 Exercises - Level 2

# 5. The radius of a circle is 30 meters
radius = 30

#    Calculate the area of a circle and assign the value to a variable named area_of_circle
area_of_circle = 3.14 * radius**2  # pi * r ** 2
print(area_of_circle)  # 2826.0

#    Calculate the circumference of a circle and assign the value to a variable named circum_of_circle
circum_of_circle = 2 * 3.14 * radius
print(circum_of_circle)  # 188.4

#    Take radius as user input and calculate the area
radius = int(input("Enter a radius: "))
area_of_circle = 3.14 * radius**2
print(area_of_circle)  # 314.0 if you enter 10
