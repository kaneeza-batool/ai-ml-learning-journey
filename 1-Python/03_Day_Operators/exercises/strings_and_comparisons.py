# Finding the length of 'python' and 'dragon' and making a falsy comparison
print(len("python"))  # 6
print(len("dragon"))  # 6
print(len("python") != len("dragon"))  # False - both have 6 letters

# Using and operator to check if 'on' is found in both 'python' and 'dragon'
print("on" in "python" and "on" in "dragon")  # True

# Using in operator to check if jargon is in the sentence
sentence = "I hope this course is not full of jargon."
print("jargon" in sentence)  # True

# There is no 'on' in both dragon and python
print("on" not in "dragon" and "on" not in "python")  # False - 'on' is in both

# Finding the length of python, converting it to float and then to string
length_of_python = len("python")
length_float = float(length_of_python)
length_str = str(length_float)
print(length_of_python)  # 6
print(length_float)  # 6.0
print(length_str, type(length_str))  # 6.0 <class 'str'>

# Checking if a number is even
number = int(input("Enter a number: "))
print("Is even:", number % 2 == 0)  # True if remainder is 0

# Checking if floor division of 7 by 3 is equal to int of 2.7
print(7 // 3 == int(2.7))  # True - both are 2

# Checking if type of '10' is equal to type of 10
print(type("10") == type(10))  # False - str and int

# Checking if int('9.8') is equal to 10
# print(int("9.8") == 10)  --> ValueError, a string with a decimal can't be converted directly to int
print(int(float("9.8")) == 10)  # False - int(9.8) is 9
