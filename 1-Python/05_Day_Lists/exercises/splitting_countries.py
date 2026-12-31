# Day 5 Exercises - Splitting Countries (Level 2)
# The countries list is imported from countries.py in this folder
from countries import countries

# 2. Find the middle country or countries in the countries list
print(len(countries))  # 195 - odd, so there is one middle country
middle_index = len(countries) // 2
print(middle_index)  # 97
print(countries[middle_index])  # Lesotho

# 3. Divide the countries list into two equal lists, if the number is odd the first half gets one more country
half = (len(countries) + 1) // 2  # adding 1 gives the extra country to the first half
first_half = countries[:half]
second_half = countries[half:]
print(len(first_half))  # 98
print(len(second_half))  # 97
print(first_half[-1])  # Lesotho
print(second_half[0])  # Liberia

# 4. Unpack the first three countries, and the rest as scandic countries
countries_to_unpack = ["China", "Russia", "USA", "Finland", "Sweden", "Norway", "Denmark"]
first, second, third, *scandic_countries = countries_to_unpack
print(first)  # China
print(second)  # Russia
print(third)  # USA
print(scandic_countries)  # ['Finland', 'Sweden', 'Norway', 'Denmark']
