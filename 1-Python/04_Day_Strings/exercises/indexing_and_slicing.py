# Day 4 Exercises - Indexing and Slicing
company = "Coding For All"

# 9. Cut (slice) out the first word of 'Coding For All'
print(company[0:6])  # Coding

# 15. What is the character at index 0 in the string 'Coding For All'?
print(company[0])  # C

# 16. What is the last index of the string 'Coding For All'?
last_index = len(company) - 1
print(last_index)  # 13 
print(company[last_index])  # l 

# 17. What character is at index 10 in the 'Coding For All' string?
print(company[10])  # space

# 18. Create an acronym or an abbreviation for the name 'Python For Everyone'
name = "Python For Everyone"
# P is at index 0, F is at index 7, E is at index 11
acronym = name[0] + name[7] + name[11]
print(acronym)  # PFE

# 19. Create an acronym or an abbreviation for the name 'Coding For All'
# C is at index 0, F is at index 7, A is at index 11
acronym = company[0] + company[7] + company[11]
print(acronym)  # CFA
