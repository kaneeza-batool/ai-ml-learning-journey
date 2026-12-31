# Day 5 Exercises - IT Companies
# The questions build on each other - each one uses the list as the previous one left it

# 6. Declare a list named it_companies with the values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

# 7. Print the list using print()
# ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)

# 8. Print the number of companies in the list
print("Number of companies:", len(it_companies))  # 7

# 9. Print the first, middle and last company
first_company = it_companies[0]
middle_company = it_companies[len(it_companies) // 2]
last_company = it_companies[-1]
print(first_company)  # Facebook
print(middle_company)  # Apple
print(last_company)  # Amazon

# 10. Print the list after modifying one of the companies
it_companies[0] = "Meta"
# ['Meta', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)

# 11. Add an IT company to it_companies
it_companies.append("Netflix")
# ['Meta', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Netflix']
print(it_companies)

# 12. Insert an IT company in the middle of the list
middle_index = len(it_companies) // 2  # 8 // 2 = 4
it_companies.insert(middle_index, "Nvidia")
# ['Meta', 'Google', 'Microsoft', 'Apple', 'Nvidia', 'IBM', 'Oracle', 'Amazon', 'Netflix']
print(it_companies)

# 13. Change one of the company names to uppercase (not IBM)
it_companies[1] = it_companies[1].upper()
# ['Meta', 'GOOGLE', 'Microsoft', 'Apple', 'Nvidia', 'IBM', 'Oracle', 'Amazon', 'Netflix']
print(it_companies)

# 14. Join it_companies with the string '#; '
# Meta#; GOOGLE#; Microsoft#; Apple#; Nvidia#; IBM#; Oracle#; Amazon#; Netflix
print("#; ".join(it_companies))

# 15. Check if a certain company exists in the it_companies list
print("Apple" in it_companies)  # True
print("Google" in it_companies)  # False - it is GOOGLE now, in is case sensitive

# 16. Sort the list using sort()
it_companies.sort()
# ['Amazon', 'Apple', 'GOOGLE', 'IBM', 'Meta', 'Microsoft', 'Netflix', 'Nvidia', 'Oracle']
print(it_companies)

# 17. Reverse the list in descending order using reverse()
it_companies.reverse()
# ['Oracle', 'Nvidia', 'Netflix', 'Microsoft', 'Meta', 'IBM', 'GOOGLE', 'Apple', 'Amazon']
print(it_companies)

# 18. Slice out the first 3 companies from the list
print(it_companies[:3])  # ['Oracle', 'Nvidia', 'Netflix']

# 19. Slice out the last 3 companies from the list
print(it_companies[-3:])  # ['GOOGLE', 'Apple', 'Amazon']

# 20. Slice out the middle company or companies from the list
# 9 companies, so there is one in the middle
middle_index = len(it_companies) // 2  # 9 // 2 = 4
print(it_companies[middle_index : middle_index + 1])  # ['Meta']

# 21. Remove the first company from the list
it_companies.pop(0)
# ['Nvidia', 'Netflix', 'Microsoft', 'Meta', 'IBM', 'GOOGLE', 'Apple', 'Amazon']
print(it_companies)

# 22. Remove the middle company or companies from the list
# 8 companies now, so there are two in the middle - Meta and IBM
middle_index = len(it_companies) // 2  # 8 // 2 = 4
del it_companies[middle_index - 1 : middle_index + 1]
print(it_companies)  # ['Nvidia', 'Netflix', 'Microsoft', 'GOOGLE', 'Apple', 'Amazon']

# 23. Remove the last company from the list
it_companies.pop()
print(it_companies)  # ['Nvidia', 'Netflix', 'Microsoft', 'GOOGLE', 'Apple']

# 24. Remove all the companies from the list
it_companies.clear()
print(it_companies)  # []

# 25. Destroy the it_companies list
del it_companies
# print(it_companies)  # NameError: name 'it_companies' is not defined
