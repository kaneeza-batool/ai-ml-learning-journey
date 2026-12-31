# Counting Items in a List
# count(): Returns the number of times an item appears in the list - count(item)
fruits = ["banana", "orange", "mango", "lemon"]
print(fruits.count("orange"))  # 1

ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))  # 3

# Finding Index of an Item
# index(): Returns the index of the first matching item, raises a ValueError if not found - index(item)
fruits = ["banana", "orange", "mango", "lemon"]
print(fruits.index("orange"))  # 1

ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.index(24))  # 2

# Reversing a List
# reverse(): Reverses the order of the list, changes the original
fruits = ["banana", "orange", "mango", "lemon"]
fruits.reverse()
print(fruits)  # ['lemon', 'mango', 'orange', 'banana']

ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.reverse()
print(ages)  # [24, 25, 24, 26, 25, 24, 19, 22]

# Sorting List Items
# sort(): Sorts the list, changes the original - sort() is ascending, sort(reverse=True) is descending
fruits = ["banana", "orange", "mango", "lemon"]
fruits.sort()
print(fruits)  # ['banana', 'lemon', 'mango', 'orange']
fruits.sort(reverse=True)
print(fruits)  # ['orange', 'mango', 'lemon', 'banana']

ages = [22, 19, 24, 25, 26, 24, 25, 24]
ages.sort()
print(ages)  # [19, 22, 24, 24, 24, 25, 25, 26]
ages.sort(reverse=True)
print(ages)  # [26, 25, 25, 24, 24, 24, 22, 19]

# sorted(): Returns a new sorted list, the original stays the same - sorted(list), sorted(list, reverse=True)
fruits = ["banana", "orange", "mango", "lemon"]
print(sorted(fruits))  # ['banana', 'lemon', 'mango', 'orange']

# Reverse order
fruits = ["banana", "orange", "mango", "lemon"]
fruits = sorted(fruits, reverse=True)
print(fruits)  # ['orange', 'mango', 'lemon', 'banana']
