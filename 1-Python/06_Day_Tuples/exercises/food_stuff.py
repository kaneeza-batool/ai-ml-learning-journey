# Day 6 Exercises - Food Stuff (Level 2)
# The questions build on each other - each one uses the tuple or list from the previous ones

# 2. Create fruits, vegetables and animal_products tuples, join the three and assign it to food_stuff_tp
fruits = ("apple", "banana", "orange", "mango", "lemon")
vegetables = ("Tomato", "Potato", "Cabbage", "Onion", "Carrot")
animal_products = ("milk", "meat", "butter", "yoghurt")

food_stuff_tp = fruits + vegetables + animal_products
# ('apple', 'banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot', 'milk', 'meat', 'butter', 'yoghurt')
print(food_stuff_tp)

# 3. Change the food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)
# ['apple', 'banana', 'orange', 'mango', 'lemon', 'Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot', 'milk', 'meat', 'butter', 'yoghurt']
print(food_stuff_lt)

# 4. Slice out the middle item or items from the food_stuff_tp tuple or the food_stuff_lt list
# 14 items, so there are two in the middle
middle_index = len(food_stuff_lt) // 2  # 14 // 2 = 7
middle_items = food_stuff_lt[middle_index - 1 : middle_index + 1]
print(middle_items)  # ['Potato', 'Cabbage']

# 5. Slice out the first three items and the last three items from the food_stuff_lt list
first_three = food_stuff_lt[:3]
last_three = food_stuff_lt[-3:]
print(first_three)  # ['apple', 'banana', 'orange']
print(last_three)  # ['meat', 'butter', 'yoghurt']

# 6. Delete the food_stuff_tp tuple completely
del food_stuff_tp
# print(food_stuff_tp)  # NameError: name 'food_stuff_tp' is not defined
