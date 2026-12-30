# Logical Operators

# and - True only if both statements are True
print(3 > 2 and 4 > 3)  # True - because both statements are true
print(3 > 2 and 4 < 3)  # False - because the second statement is false
print(3 < 2 and 4 < 3)  # False - because both statements are false
print("True and True: ", True and True)  # True

# or - True if at least one statement is True
print(3 > 2 or 4 > 3)  # True - because both statements are true
print(3 > 2 or 4 < 3)  # True - because one of the statements is true
print(3 < 2 or 4 < 3)  # False - because both statements are false
print("True or False:", True or False)  # True

# not - flips True to False and False to True
print(not 3 > 2)  # False - because 3 > 2 is True, and not True gives False
print(not True)  # False
print(not False)  # True
print(not not True)  # True
print(not not False)  # False
