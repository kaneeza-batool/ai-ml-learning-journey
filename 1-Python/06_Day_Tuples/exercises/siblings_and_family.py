# Day 6 Exercises - Siblings and Family
# The questions build on each other - each one uses the tuples from the previous ones

# 1. Create an empty tuple
empty_tuple = ()
empty_tuple = tuple()
print(empty_tuple)  # ()

# 2. Create a tuple containing names of your sisters and a tuple containing names of your brothers (imaginary siblings are fine)
sisters = ("Farhana", "Ayesha", "Fariya", "Zainab")
brothers = ("Ali", "Zaid", "Hammad", "Zohaib", "Mustaqeem")

# 3. Join the brothers and sisters tuples and assign it to siblings
siblings = sisters + brothers
# ('Farhana', 'Ayesha', 'Fariya', 'Zainab', 'Ali', 'Zaid', 'Hammad', 'Zohaib', 'Mustaqeem')
print(siblings)

# 4. How many siblings do you have?
print(len(siblings))  # 9

# 5. Modify the siblings tuple and add the names of your father and mother, and assign it to family_members
# a tuple is immutable, so change it to a list, add the names, then change it back to a tuple
siblings = list(siblings)
siblings.append("Amina")
siblings.append("Ahmad Faraz")
family_members = tuple(siblings)
# ('Farhana', 'Ayesha', 'Fariya', 'Zainab', 'Ali', 'Zaid', 'Hammad', 'Zohaib', 'Mustaqeem', 'Amina', 'Ahmad Faraz')
print(family_members)

# Level 2

# 1. Unpack siblings and parents from family_members
# *siblings collects everything except the last two items into a list
*siblings, mother, father = family_members
# ['Farhana', 'Ayesha', 'Fariya', 'Zainab', 'Ali', 'Zaid', 'Hammad', 'Zohaib', 'Mustaqeem']
print(siblings)
print(mother)  # Amina
print(father)  # Ahmad Faraz
