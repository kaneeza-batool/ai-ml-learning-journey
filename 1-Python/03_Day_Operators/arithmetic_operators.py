# Arithmetic Operators

# addition
print(2 + 3)  # 5
# subtraction
print(3 - 1)  # 2
# multiplication
print(2 * 3)  # 6
# division -> gives floating number
print(3 / 2)  # 1.5
# exponential
print(3**2)  # 9
# modulus
print(3 % 2)  # 1
# floor division (rounds off)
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

# Floating Numbers
print("Floating Point Number, PI:", 3.14)
print("Floating Point Number, gravity:", 9.81)

# Complex numbers
print("Complex number: ", 1 + 1j)
print("Multiplying complex numbers: ", (1 + 1j) * (1 - 1j))


a = 5
b = 4

total = a + b  # not using sum (as a name of variable) as sum is built in function
diff = a - b
product = a * b
division = a / b
remainder = a % b
floor_division = a // b
exponential = a**b

print("a + b = ", total)
print("a - b = ", diff)
print("a * b = ", product)
print("a / b = ", division)
print("a % b = ", remainder)
print("a // b = ", floor_division)
print("a ** b = ", exponential)

# Calculating area of a circle
radius = 10
area_of_circle = 3.14 * radius**2
print("Area of a Circle: ", area_of_circle)

# Calculating area of a rectangle
length = 10
width = 20
area_of_rectangle = length * width
print("Area of rectangle: ", area_of_rectangle)

# Calculating a weight of an object
mass = 75
gravity = 9.81
weight = mass * gravity
print(weight, "N")

# Calculate the density of a liquid
mass = 75
volume = 0.075
density = mass / volume
print(density, "kg/m^3")
