# Day 3 Exercises - Strings and Comparisons

# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement
print(len("python"))  # 6
print(len("dragon"))  # 6
print(len("python") != len("dragon"))  # False - both have 6 letters

# 13. Use and operator to check if 'on' is found in both 'python' and 'dragon'
print("on" in "python" and "on" in "dragon")  # True

# 14. I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence
sentence = "I hope this course is not full of jargon."
print("jargon" in sentence)  # True

# 15. There is no 'on' in both dragon and python
print("on" not in "dragon" and "on" not in "python")  # False - 'on' is in both

# 16. Find the length of the text python and convert the value to float and convert it to string
length_of_python = len("python")
length_float = float(length_of_python)
length_str = str(length_float)
print(length_of_python)  # 6
print(length_float)  # 6.0
print(length_str, type(length_str))  # 6.0 <class 'str'>

# 17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
number = int(input("Enter a number: "))
print("Is even:", number % 2 == 0)  # True if the remainder is 0

# 18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7
print(7 // 3 == int(2.7))  # True - both are 2

# 19. Check if type of '10' is equal to type of 10
print(type("10") == type(10))  # False - str and int

# 20. Check if int('9.8') is equal to 10
# print(int("9.8") == 10)  # ValueError - a string with a decimal can't be converted directly to int
print(int(float("9.8")) == 10)  # False - int(9.8) is 9
