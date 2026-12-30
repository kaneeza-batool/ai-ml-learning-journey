# String Methods
challenge = "thirty days of python"

# capitalize(): Converts the first character of the string to a capital letter
print(challenge.capitalize())  # Thirty days of python

# count(): Returns occurrences of a substring in a string - count(substring, start, end)
print(challenge.count("y"))  # 3
print(challenge.count("y", 7, 14))  # 1
print(challenge.count("th"))  # 2

# endswith(): Checks if a string ends with a specified ending
print(challenge.endswith("on"))  # True
print(challenge.endswith("tion"))  # False

# expandtabs(): Replaces tab characters with spaces, default tab size is 8 - it takes tab size as an argument
challenge1 = "thirty\tdays\tof\tpython"
print(challenge1.expandtabs())  # thirty  days    of      python
print(challenge1.expandtabs(10))  # thirty    days      of        python

# find(): Returns the index of the first occurrence of a substring, if not found returns -1
print(challenge.find("y"))  # 5
print(challenge.find("th"))  # 0

# rfind(): Returns the index of the last occurrence of a substring, if not found returns -1
print(challenge.rfind("y"))  # 16
print(challenge.rfind("th"))  # 17

# format(): Formats a string into a nicer output
first_name = "Asabeneh"
last_name = "Yetayeh"
age = 25
job = "teacher"
country = "Pakistan"
sentence = "I am {} {}. I am a {}. I am {} years old. I live in {}.".format(
    first_name, last_name, job, age, country
)
# I am Asabeneh Yetayeh. I am a teacher. I am 25 years old. I live in Pakistan.
print(sentence)

radius = 10
pi = 3.14
area = pi * radius**2
result = "The area of a circle with radius {} is {}.".format(str(radius), str(area))
print(result)  # The area of a circle with radius 10 is 314.0.

# index(): Returns the lowest index of a substring - index(substring, start, end)
# If the substring is not found it raises a ValueError
sub_string = "da"
print(challenge.index(sub_string))  # 7
# print(challenge.index(sub_string, 9))  # ValueError - no "da" after index 9

# rindex(): Returns the highest index of a substring - rindex(substring, start, end)
# If the substring is not found it raises a ValueError
sub_string = "da"
print(challenge.rindex(sub_string))  # 7
# print(challenge.rindex(sub_string, 9))  # ValueError - no "da" after index 9
print(challenge.rindex("on", 8))  # 19

# isalnum(): Checks if all characters are alphanumeric (letters or numbers)
challenge1 = "ThirtyDaysPython"
print(challenge1.isalnum())  # True

challenge1 = "30DaysPython"
print(challenge1.isalnum())  # True

challenge1 = "thirty days of python"
print(challenge1.isalnum())  # False - space is not an alphanumeric character

challenge1 = "thirty days of python 2019"
print(challenge1.isalnum())  # False

# isalpha(): Checks if all characters are alphabet characters (a-z and A-Z)
print(challenge.isalpha())  # False - space is not an alphabet
challenge1 = "ThirtyDaysPython"
print(challenge1.isalpha())  # True
num = "123"
print(num.isalpha())  # False

# isdecimal(): Checks if all characters in a string are decimal (0-9)
print(challenge.isdecimal())  # False
num = "123"
print(num.isdecimal())  # True
num = "\u00b2"  # \u00b2 is a Unicode escape sequence for the character ² (superscript two)
print(num.isdecimal())  # False

# isdigit(): Checks if all characters in a string are digits (0-9 and some number symbols like ²)
num = "12 3"
print(num.isdigit())  # False - space is not a number

# isnumeric(): Checks if all characters are numbers or number related (like isdigit(), but accepts more symbols, like ½)
num = "10"
print(num.isnumeric())  # True
num = "\u00bd"  # ½
print(num.isnumeric())  # True
num = "10.5"
print(num.isnumeric())  # False

# isidentifier(): Checks if a string is a valid variable name
challenge1 = "30DaysOfPython"
print(challenge1.isidentifier())  # False - a variable name can't start with a number
challenge1 = "thirty_days_of_python"
print(challenge1.isidentifier())  # True

# islower(): Checks if all alphabet characters in the string are lowercase
print(challenge.islower())  # True
challenge1 = "Thirty days of python"
print(challenge1.islower())  # False

# isupper(): Checks if all alphabet characters in the string are uppercase
print(challenge.isupper())  # False
challenge1 = "THIRTY DAYS OF PYTHON"
print(challenge1.isupper())  # True

# join(): Returns a concatenated string
web_tech = ["HTML", "CSS", "JavaScript", "React"]
result = " ".join(web_tech)
print(result)  # HTML CSS JavaScript React

# strip(): Removes all given characters from the beginning and end of the string
challenge1 = "thirty days of pythoonnn"
print(challenge1.strip("noth"))  # irty days of py

# replace(): Replaces a substring with a given string
print(challenge.replace("python", "coding"))  # thirty days of coding

# split(): Splits the string, using the given string or space as a separator
print(challenge.split())  # ['thirty', 'days', 'of', 'python']
challenge1 = "thirty, days, of, python"
print(challenge1.split(", "))  # ['thirty', 'days', 'of', 'python']

# title(): Returns a title cased string
print(challenge.title())  # Thirty Days Of Python

# swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase
print(challenge.swapcase())  # THIRTY DAYS OF PYTHON
challenge1 = "Thirty Days Of Python"
print(challenge1.swapcase())  # tHIRTY dAYS oF pYTHON

# startswith(): Checks if a string starts with the specified string
print(challenge.startswith("thirty"))  # True
challenge1 = "30 days of python"
print(challenge1.startswith("thirty"))  # False
