# Accessing List Items

# Positive Indexing - starts from 0
fruits = ["banana", "orange", "mango", "lemon"]
first_fruit = fruits[0]
print(first_fruit)  # banana
second_fruit = fruits[1]
print(second_fruit)  # orange
last_fruit = fruits[3]
print(last_fruit)  # lemon
last_index = len(fruits) - 1
last_fruit = fruits[last_index]
print(last_fruit)  # lemon

# Negative Indexing - starts from the end, -1 is the last item
fruits = ["banana", "orange", "mango", "lemon"]
first_fruit = fruits[-4]
last_fruit = fruits[-1]
second_last = fruits[-2]
print(first_fruit)  # banana
print(last_fruit)  # lemon
print(second_last)  # mango

# Unpacking List Items
# *rest collects all the remaining items into a list
items = ["item1", "item2", "item3", "item4", "item5"]
first_item, second_item, third_item, *rest = items
print(first_item)  # item1
print(second_item)  # item2
print(third_item)  # item3
print(rest)  # ['item4', 'item5']

first, second, third, *rest, tenth = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(first)  # 1
print(second)  # 2
print(third)  # 3
print(rest)  # [4, 5, 6, 7, 8, 9]
print(tenth)  # 10

countries = [
    "Germany",
    "France",
    "Belgium",
    "Sweden",
    "Denmark",
    "Finland",
    "Norway",
    "Iceland",
    "Estonia",
]
gr, fr, bg, sw, *scandic, es = countries
print(gr)  # Germany
print(fr)  # France
print(bg)  # Belgium
print(sw)  # Sweden
print(scandic)  # ['Denmark', 'Finland', 'Norway', 'Iceland']
print(es)  # Estonia

# Slicing Items from a List
# list[start:stop:step] - returns a new list, does not include stop
# Default values: start = 0, stop = len(list), step = 1

# Slicing with positive indexes
fruits = ["banana", "orange", "mango", "lemon"]
all_fruits = fruits[0:4]
print(all_fruits)  # ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:]  # no stop - goes up to the end
print(all_fruits)  # ['banana', 'orange', 'mango', 'lemon']
orange_and_mango = fruits[1:3]
print(orange_and_mango)  # ['orange', 'mango']
orange_mango_lemon = fruits[1:]
print(orange_mango_lemon)  # ['orange', 'mango', 'lemon']
banana_and_mango = fruits[::2]  # step 2 takes every second item
print(banana_and_mango)  # ['banana', 'mango']

# Slicing with negative indexes
fruits = ["banana", "orange", "mango", "lemon"]
all_fruits = fruits[-4:]
print(all_fruits)  # ['banana', 'orange', 'mango', 'lemon']
orange_and_mango = fruits[-3:-1]
print(orange_and_mango)  # ['orange', 'mango']
orange_mango_lemon = fruits[-3:]
print(orange_mango_lemon)  # ['orange', 'mango', 'lemon']
reverse_fruits = fruits[::-1]  # a step of -1 goes backwards
print(reverse_fruits)  # ['lemon', 'mango', 'orange', 'banana']
