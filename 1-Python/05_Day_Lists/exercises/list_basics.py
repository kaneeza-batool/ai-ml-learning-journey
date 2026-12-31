# Day 5 Exercises - List Basics

# 1. Declare an empty list
empty_list = list()
empty_list = []
print(empty_list)  # []

# 2. Declare a list with more than 5 items
# not naming it list - list is a built-in function
items = ["item1", "item2", "item3", "item4", "item5", "item6", "item7"]

# 3. Find the length of your list
print(len(items))  # 7

# 4. Get the first item, the middle item and the last item of the list
first_item = items[0]
middle_index = len(items) // 2  # // gives an integer, an index cannot be a float
middle_item = items[middle_index]
last_index = len(items) - 1
last_item = items[last_index]
print(first_item)  # item1
print(middle_item)  # item4
print(last_item)  # item7

# 5. Declare a list called mixed_data_types and put in your name, age, height, marital status and address
mixed_data_types = ["Kaneeza", 25, 1.6, "Single", "Sukkur, Pakistan"]
print(mixed_data_types)  # ['Kaneeza', 25, 1.6, 'Single', 'Sukkur, Pakistan']
