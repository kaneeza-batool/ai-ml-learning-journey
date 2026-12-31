# Day 5 Exercises - Student Ages (Level 2)
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# 1. Use the ages of the 10 students above
# Sort the list and find the min and max age
ages.sort()
print(ages)  # [19, 19, 20, 22, 24, 24, 24, 25, 25, 26]
min_age = ages[0]  # the list is sorted, so the first item is the smallest
max_age = ages[-1]  # and the last item is the biggest
print("Min age:", min_age)  # 19
print("Max age:", max_age)  # 26

# Add the min age and the max age to the list again
ages.append(min_age)
ages.append(max_age)
print(ages)  # [19, 19, 20, 22, 24, 24, 24, 25, 25, 26, 19, 26]

# Find the median age (the middle item, or the two middle items added and divided by 2)
ages.sort()  # the list has to be sorted again after adding items
print(ages)  # [19, 19, 19, 20, 22, 24, 24, 24, 25, 25, 26, 26]
middle_index = len(ages) // 2  # 12 // 2 = 6, so the two middle items are at 5 and 6
median_age = (ages[middle_index - 1] + ages[middle_index]) / 2
print("Median age:", median_age)  # 24.0

# Find the average age (sum of all the items divided by the number of items)
average_age = sum(ages) / len(ages)  # 273 / 12
print("Average age:", average_age)  # 22.75

# Find the range of the ages (max minus min)
age_range = max_age - min_age  # not naming it range - range is a built-in function
print("Range of ages:", age_range)  # 7

# Compare the values of (min - average) and (max - average) using abs()
# abs() removes the minus sign
min_difference = abs(min_age - average_age)
max_difference = abs(max_age - average_age)
print("Min - average:", min_difference)  # 3.75
print("Max - average:", max_difference)  # 3.25
print(min_difference > max_difference)  # True - the min age is further from the average
