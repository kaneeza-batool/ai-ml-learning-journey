# Day 4 Exercises - Replacing, Splitting, Stripping and Joining
company = "Coding For All"

# 11. Replace the word 'coding' in 'Coding For All' with 'Python'
print(company.replace("Coding", "Python"))  # Python For All

# 12. Change 'Python for Everyone' to 'Python for All' using the replace method or other methods
text = "Python for Everyone"
print(text.replace("Everyone", "All"))  # Python for All

# 13. Split the string 'Coding For All' using space as the separator (split())
print(company.split(" "))  # ['Coding', 'For', 'All']

# 14. Split "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" at the comma
companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(
    companies.split(", ")
)  # ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 30. Remove the leading and trailing spaces from '   Coding For All      '
text = "   Coding For All      "
print(text.strip(" "))  # Coding For All
print(len(text), len(text.strip(" ")))  # 23 14 - 9 spaces removed

# 32. Turn the list ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon'] into a string,
#     separating each word with a hash and a space ('# ')
frameworks = [
    "Django",
    "Flask",
    "Bottle",
    "Pyramid",
    "Falcon",
]
print("# ".join(frameworks))  # Django# Flask# Bottle# Pyramid# Falcon
