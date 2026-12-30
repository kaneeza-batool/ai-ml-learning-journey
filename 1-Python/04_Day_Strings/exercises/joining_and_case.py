# Day 4 Exercises - Joining Strings and Changing Case

# 1. Concatenate 'Thirty', 'Days', 'Of', 'Python' into a single string: 'Thirty Days Of Python'
first = "Thirty"
second = "Days"
third = "Of"
fourth = "Python"
print(first + " " + second + " " + third + " " + fourth)  # Thirty Days Of Python

# 2. Concatenate 'Coding', 'For', 'All' into a single string: 'Coding For All'
first = "Coding"
second = "For"
third = "All"
print(first + " " + second + " " + third)  # Coding For All

# 3. Declare a variable named company and assign it the value 'Coding For All'
company = "Coding For All"

# 4. Print the variable company using print()
print(company)  # Coding For All

# 5. Print the length of the company string using len()
print(len(company))  # 14

# 6. Change all the characters to uppercase letters using upper()
print(company.upper())  # CODING FOR ALL

# 7. Change all the characters to lowercase letters using lower()
print(company.lower())  # coding for all

# 8. Use capitalize(), title() and swapcase() to format the value of 'Coding For All'
print(company.capitalize())  # Coding for all - capitalize() also makes the rest lowercase
print(company.title())  # Coding For All
print(company.swapcase())  # cODING fOR aLL
