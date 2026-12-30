# Comparison Operators
print(3 > 2)  # True
print(3 >= 2)  # True
print(3 < 2)  # False
print(2 < 3)  # True
print(2 <= 3)  # True
print(3 == 2)  # False
print(3 != 2)  # True
print(len("mango") == len("avocado"))  # False
print(len("mango") != len("avocado"))  # True
print(len("mango") < len("avocado"))  # True
print(len("milk") != len("meat"))  # False
print(len("milk") == len("meat"))  # True
print(len("tomato") == len("potato"))  # True
print(len("python") > len("dragon"))  # False

# Comparing something gives either True or False
print("True == True: ", True == True)  # True
print("True == False: ", True == False)  # False
print("False == False:", False == False)  # True

# Identity and Membership Operators
# is: Returns True if both variables are the same object (x is y)
# is not: Returns True if both variables are not the same object (x is not y)
# in: Returns True if the queried list contains a certain item (x in y)
# not in: Returns True if the queried list doesn't have a certain item (x not in y)
print("1 is 1", 1 is 1)  # True - because the data values are the same
print("1 is not 2", 1 is not 2)  # True
print("A in KANEEZA", "A" in "KANEEZA")  # True - A is found in the string
print("A in kaneeza", "A" in "kaneeza")  # False - case sensitive
print("B not in batool", "B" not in "batool")  # True - there is no uppercase B in batool
print("coding" in "coding for all")  # True - coding for all has the word coding
print("a in an: ", "a" in "an")  # True
print("4 is 2 ** 2:", 4 is 2**2)  # True
