# Day 4 Exercises - Escape Sequences and String Formatting

# 33. Use the new line escape sequence to print these two sentences on separate lines:
#     I am enjoying this challenge.
#     I just wonder what is next.
# I am enjoying this challenge.
# I just wonder what is next.
print("I am enjoying this challenge.\nI just wonder what is next.")

# 34. Use the tab escape sequence to print this table:
#     Name      Age     Country   City
#     Asabeneh  250     Finland   Helsinki
print("Name\t\tAge\tCountry\tCity")  # Name            Age     Country City
print("Asabeneh\t250\tFinland\tHelsinki")  # Asabeneh        250     Finland Helsinki

# 35. Use string formatting to print:
#     The area of a circle with radius 10 is 314 meters square.
radius = 10
area = 3.14 * radius**2
# The area of a circle with radius 10 is 314 meters square.
print(f"The area of a circle with radius {radius} is {area:.0f} meters square.")

# 36. Use string formatting to print these lines:
#     8 + 6 = 14
#     8 - 6 = 2
#     8 * 6 = 48
#     8 / 6 = 1.33
#     8 % 6 = 2
#     8 // 6 = 1
#     8 ** 6 = 262144
a = 8
b = 6
print(f"{a} + {b} = {a + b}")  # 8 + 6 = 14
print(f"{a} - {b} = {a - b}")  # 8 - 6 = 2
print(f"{a} * {b} = {a * b}")  # 8 * 6 = 48
print(f"{a} / {b} = {a / b:.2f}")  # 8 / 6 = 1.33
print(f"{a} % {b} = {a % b}")  # 8 % 6 = 2
print(f"{a} // {b} = {a // b}")  # 8 // 6 = 1
print(f"{a} ** {b} = {a ** b}")  # 8 ** 6 = 262144
