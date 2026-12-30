# String Formatting

# Old Style String Formatting (% Operator)
# %s - String (or any object with a string representation, like numbers)
# %d - Integers
# %f - Floating point numbers
# %.2f - Floating point numbers with a fixed number of digits after the point (here 2)

# Strings only
first_name = "Kaneeza"
last_name = "Batool"
language = "Python"
formated_string = "I am %s %s. I teach %s" % (first_name, last_name, language)
print(formated_string)  # I am Kaneeza Batool. I teach Python

# Strings and numbers
radius = 10
pi = 3.14
area = pi * radius**2
formated_string = "The area of circle with a radius %d is %.2f." % (radius, area)  # .2f - 2 digits after the point
print(formated_string)  # The area of circle with a radius 10 is 314.00.

python_libraries = ["Django", "Flask", "Numpy", "Matplotlib", "Pandas"]
formated_string = "The following are python libraries: %s" % (python_libraries)
# The following are python libraries: ['Django', 'Flask', 'Numpy', 'Matplotlib', 'Pandas']
print(formated_string)

# New Style String Formatting (str.format)
first_name = "Asabeneh"
last_name = "Yetayeh"
language = "Python"
formated_string = "I am {} {}. I teach {}".format(first_name, last_name, language)
print(formated_string)  # I am Asabeneh Yetayeh. I teach Python

a = 4
b = 3
print("{} + {} = {}".format(a, b, a + b))  # 4 + 3 = 7
print("{} - {} = {}".format(a, b, a - b))  # 4 - 3 = 1
print("{} * {} = {}".format(a, b, a * b))  # 4 * 3 = 12
print("{} / {} = {:.2f}".format(a, b, a / b))  # 4 / 3 = 1.33 - :.2f limits it to 2 digits after the point
print("{} % {} = {}".format(a, b, a % b))  # 4 % 3 = 1
print("{} // {} = {}".format(a, b, a // b))  # 4 // 3 = 1
print("{} ** {} = {}".format(a, b, a**b))  # 4 ** 3 = 64

# Strings and numbers
radius = 10
pi = 3.14
area = pi * radius**2
formated_string = "The area of a circle with a radius {} is {:.2f}.".format(radius, area)
print(formated_string)  # The area of a circle with a radius 10 is 314.00.

# String Interpolation / f-Strings
a = 4
b = 3
print(f"{a} + {b} = {a + b}")  # 4 + 3 = 7
print(f"{a} - {b} = {a - b}")  # 4 - 3 = 1
print(f"{a} * {b} = {a * b}")  # 4 * 3 = 12
print(f"{a} / {b} = {a / b:.2f}")  # 4 / 3 = 1.33
print(f"{a} % {b} = {a % b}")  # 4 % 3 = 1
print(f"{a} // {b} = {a // b}")  # 4 // 3 = 1
print(f"{a} ** {b} = {a ** b}")  # 4 ** 3 = 64
