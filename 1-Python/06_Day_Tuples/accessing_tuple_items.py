# Accessing Tuple Items

# Positive Indexing - starts from 0
fruits = ("banana", "orange", "mango", "lemon")
first_fruit = fruits[0]
second_fruit = fruits[1]
last_index = len(fruits) - 1
last_fruit = fruits[last_index]
print(first_fruit)  # banana
print(second_fruit)  # orange
print(last_fruit)  # lemon

# Negative Indexing - starts from the end, -1 is the last item
fruits = ("banana", "orange", "mango", "lemon")
first_fruit = fruits[-4]
second_fruit = fruits[-3]
last_fruit = fruits[-1]
print(first_fruit)  # banana
print(second_fruit)  # orange
print(last_fruit)  # lemon

# Slicing Tuples
# tuple[start:stop] - returns a new tuple, does not include stop

# Slicing with positive indexes
fruits = ("banana", "orange", "mango", "lemon")
all_fruits = fruits[0:4]
print(all_fruits)  # ('banana', 'orange', 'mango', 'lemon')
all_fruits = fruits[0:]  # no stop - goes up to the end
print(all_fruits)  # ('banana', 'orange', 'mango', 'lemon')
orange_mango = fruits[1:3]
print(orange_mango)  # ('orange', 'mango')
orange_to_the_rest = fruits[1:]
print(orange_to_the_rest)  # ('orange', 'mango', 'lemon')

# Slicing with negative indexes
fruits = ("banana", "orange", "mango", "lemon")
all_fruits = fruits[-4:]
print(all_fruits)  # ('banana', 'orange', 'mango', 'lemon')
orange_mango = fruits[-3:-1]
print(orange_mango)  # ('orange', 'mango')
orange_to_the_rest = fruits[-3:]
print(orange_to_the_rest)  # ('orange', 'mango', 'lemon')
