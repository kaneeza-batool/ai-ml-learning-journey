# Modifying Lists
# A list is ordered and mutable (its items can be changed)
fruits = ["banana", "orange", "mango", "lemon"]
fruits[0] = "avocado"
print(fruits)  # ['avocado', 'orange', 'mango', 'lemon']
last_index = len(fruits) - 1
fruits[last_index] = "lime"
print(fruits)  # ['avocado', 'orange', 'mango', 'lime']

# Checking Items in a List
# in: Returns True if the item is in the list
fruits = ["banana", "orange", "mango", "lemon"]
does_exist = "banana" in fruits
print(does_exist)  # True
does_exist = "limes" in fruits
print(does_exist)  # False

# Adding Items to a List
# append(): Adds an item to the end of the list - append(item)
fruits = ["banana", "orange", "mango", "lemon"]
fruits.append("apple")
print(fruits)  # ['banana', 'orange', 'mango', 'lemon', 'apple']
fruits.append("lime")
print(fruits)  # ['banana', 'orange', 'mango', 'lemon', 'apple', 'lime']

# Inserting Items into a List
# insert(): Inserts a single item at an index, other items shift to the right - insert(index, item)
fruits = ["banana", "orange", "mango", "lemon"]
fruits.insert(2, "apple")
print(fruits)  # ['banana', 'orange', 'apple', 'mango', 'lemon']
fruits.insert(3, "lime")
print(fruits)  # ['banana', 'orange', 'apple', 'lime', 'mango', 'lemon']

# Removing Items from a List
# remove(): Removes the first matching item - remove(item)
fruits = ["banana", "orange", "mango", "lemon"]
fruits.remove("banana")
print(fruits)  # ['orange', 'mango', 'lemon']
fruits.remove("lemon")
print(fruits)  # ['orange', 'mango']

# Removing Items using pop()
# pop(): Removes the item at an index, or the last item if no index is given - pop(index)
fruits = ["banana", "orange", "mango", "lemon"]
fruits.pop()
print(fruits)  # ['banana', 'orange', 'mango']
fruits.pop(0)
print(fruits)  # ['orange', 'mango']

# Removing Items using del
# del list[index] - deletes a single item
# del list[start:stop] - deletes a range of items, does not include stop
# del list - deletes the list completely
fruits = ["banana", "orange", "mango", "lemon", "kiwi", "lime"]
del fruits[0]
print(fruits)  # ['orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[1]
print(fruits)  # ['orange', 'lemon', 'kiwi', 'lime']
del fruits[1:3]  # deletes indexes 1 and 2, but not 3
print(fruits)  # ['orange', 'lime']
del fruits
# print(fruits)  # NameError: name 'fruits' is not defined

# Clearing List Items
# clear(): Empties the list
fruits = ["banana", "orange", "mango", "lemon"]
fruits.clear()
print(fruits)  # []
