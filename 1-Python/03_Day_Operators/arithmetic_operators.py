# Arithmetic Operators

# Addition
print(2 + 3)  # 5
# Subtraction
print(3 - 1)  # 2
# Multiplication
print(2 * 3)  # 6
# Division - always gives a float
print(3 / 2)  # 1.5
# Exponentiation
print(3**2)  # 9
# Modulus - gives the remainder
print(3 % 2)  # 1
# Floor Division - drops the decimal part
print(3 // 2)  # 1

# Integers
print("Addition: ", 1 + 2)  # 3
print("Subtraction: ", 2 - 1)  # 1
print("Multiplication: ", 2 * 3)  # 6
print("Division: ", 4 / 2)  # 2.0
print("Division: ", 6 / 2)  # 3.0
print("Division: ", 7 / 2)  # 3.5
print("Division without the remainder: ", 7 // 2)  # 3
print("Modulus: ", 3 % 2)  # 1
print("Exponentiation: ", 2**3)  # 8

# Floating Point Numbers
print("Floating Point Number, PI:", 3.14)  # 3.14
print("Floating Point Number, gravity:", 9.81)  # 9.81

# Complex Numbers
print("Complex number: ", 1 + 1j)  # (1+1j)
print("Multiplying complex numbers: ", (1 + 1j) * (1 - 1j))  # (2+0j)

# Arithmetic Operators with Variables
a = 5
b = 4

total = a + b  # not naming it sum - sum is a built-in function
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a**b

print("a + b = ", total)  # 9
print("a - b = ", diff)  # 1
print("a * b = ", product)  # 20
print("a / b = ", division)  # 1.25
print("a % b = ", remainder)  # 1
print("a // b = ", floor_division)  # 1
print("a ** b = ", exponential)  # 625

# Calculating Area of a Circle
radius = 10
area_of_circle = 3.14 * radius**2
print("Area of a Circle: ", area_of_circle)  # 314.0

# Calculating Area of a Rectangle
length = 10
width = 20
area_of_rectangle = length * width
print("Area of rectangle: ", area_of_rectangle)  # 200

# Calculating Weight of an Object
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, "N")  # 735.75 N

# Calculating Density of a Liquid
mass = 75
volume = 0.075
density = mass / volume
print(density, "kg/m^3")  # 1000.0 kg/m^3
