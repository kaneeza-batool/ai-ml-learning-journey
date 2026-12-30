# Strings as Sequences
language = "Python"

# Unpacking Characters
a, b, c, d, e, f = language  # unpacking sequence characters into variables
print(a)  # P
print(b)  # y
print(c)  # t
print(d)  # h
print(e)  # o
print(f)  # n

# Accessing Characters in Strings by Index
first_letter = language[0]
print(first_letter)  # P
second_letter = language[1]
print(second_letter)  # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)  # n

# Negative indexing - starts from the end, -1 is the last character
last_letter = language[-1]
print(last_letter)  # n
second_last = language[-2]
print(second_last)  # o

# Slicing Python Strings
# string[start:stop] - starts at start index and goes up to stop, but does not include stop
first_three = language[0:3]  # starts at zero index and goes up to 3 but does not include 3
print(first_three)  # Pyt
last_three = language[3:6]
print(last_three)  # hon
last_three = language[-3:]
print(last_three)  # hon
last_three = language[3:]
print(last_three)  # hon

# Reversing a String
# string[start:stop:step] - a step of -1 goes backwards
greeting = "Hello, World"
print(greeting[::-1])  # dlroW ,olleH

# Skipping Characters While Slicing
pto = language[0::2]  # step 2 takes every second character
print(pto)  # Pto
