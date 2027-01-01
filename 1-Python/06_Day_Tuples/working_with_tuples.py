# Changing Tuples to Lists
# A tuple is immutable (its items cannot be changed) - to modify it, change it to a list and then back to a tuple
fruits = ("banana", "orange", "mango", "lemon")
fruits = list(fruits)
fruits[0] = "apple"
print(fruits)  # ['apple', 'orange', 'mango', 'lemon']
fruits = tuple(fruits)
print(fruits)  # ('apple', 'orange', 'mango', 'lemon')

# Checking an Item in a Tuple
# in: Returns True if the item is in the tuple
fruits = ("banana", "orange", "mango", "lemon")
print("orange" in fruits)  # True
print("apple" in fruits)  # False
# fruits[0] = "apple"  # TypeError: 'tuple' object does not support item assignment

# Joining Tuples
# Using the + operator: Returns a new tuple, the original tuples stay the same - tuple1 + tuple2
fruits = ("banana", "orange", "mango", "lemon")
vegetables = ("Tomato", "Potato", "Cabbage", "Onion", "Carrot")
fruits_and_vegetables = fruits + vegetables
# ('banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
print(fruits_and_vegetables)

# Deleting Tuples
# It is not possible to remove a single item from a tuple, but del deletes the tuple completely
fruits = ("banana", "orange", "mango", "lemon")
del fruits
# print(fruits)  # NameError: name 'fruits' is not defined
