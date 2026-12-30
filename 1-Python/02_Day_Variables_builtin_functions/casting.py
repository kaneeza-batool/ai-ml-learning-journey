# Type Casting

# int to float
num_int = 10
print("num_int", num_int)  # num_int 10
num_float = float(num_int)
print("num_float:", num_float)  # num_float: 10.0

# float to int
gravity = 9.81
print(int(gravity))  # 9

# int to str
num_str = str(num_int)
print(num_str)  # 10 - it is a string now

# str to int or float
num_str = "10.6"
num_float = float(num_str)  # convert the string to a float first
num_int = int(num_float)  # then convert the float to an integer
# print("num_int:", int(num_str))  # ValueError - "10.6" has a decimal, so it can't be converted directly to int ("10" would work)
print("num_float:", float(num_str))  # num_float: 10.6

# str to list
first_name = "Kaneeza"
print(first_name)  # Kaneeza
first_name_to_list = list(first_name)
print(first_name_to_list)  # ['K', 'a', 'n', 'e', 'e', 'z', 'a']
