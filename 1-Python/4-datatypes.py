# datatypes

print(type(10))  # int
print(type(3.14))  # float
print(type(1 + 3j))  # complex number
print(type("Kaneeza"))  # string
print(type([1, 2, 3]))  # list
print(type({"name": "Kaneeza"}))  # dictionary
print(type({9.8, 3.14, 2.7}))  # set
print(type((9.8, 3.14, 2.7)))  # tuple

first_name = "Kaneeza"  # str
last_name = "Batool"  # str
country = "Pakistan"  # str
city = "Sukkur"  # str
age = 98  # int

print(type(first_name))
print(type(last_name))
print(type(country))
print(type(city))
print(type(age))

# type casting
# int to float
num_int = 10
print("num_int", num_int)  # 10
num_float = float(num_int)
print("num_float:", num_float)  # 10.0

# float to int
gravity = 9.81
print(int(gravity))  # 9

# int to str
num_str = str(num_int)
print(num_str)  # "10"

# str to int or float
num_str = "10.6"
num_float = float(num_str)  # Convert the string to a float first
num_int = int(num_float)  # Then convert the float to an integer
# print("num_int:", int(num_str))  --> no direct conversion from string to int is allowed because it is 10.6, not converting because of .6, 10 would have easily converted to int
print("num_float:", float(num_str))  # 10.6

# str to list
first_name = "Kaneeza"
print(first_name)
first_name_to_list = list(first_name)
print(first_name_to_list)
