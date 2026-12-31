# Creating a List

# Using the built-in list() function
empty_list = list()
print(len(empty_list))  # 0

# Using square brackets
empty_list = []
print(len(empty_list))  # 0

fruits = ["banana", "orange", "mango", "lemon"]
vegetables = ["Tomato", "Potato", "Cabbage", "Onion", "Carrot"]
animal_products = ["milk", "meat", "butter", "yoghurt"]
web_techs = ["HTML", "CSS", "JS", "React", "Redux", "Node", "MongoDB"]
countries = ["Finland", "Estonia", "Denmark", "Sweden", "Norway"]

# Checking the Length of a List using len()
print("Fruits:", fruits)  # ['banana', 'orange', 'mango', 'lemon']
print("Number of fruits:", len(fruits))  # 4
print("vegetables:", vegetables)  # ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
print("Number of vegetables:", len(vegetables))  # 5
print("Animal products:", animal_products)  # ['milk', 'meat', 'butter', 'yoghurt']
print("Number of animal products:", len(animal_products))  # 4
print("Web technologies:", web_techs)  # ['HTML', 'CSS', 'JS', 'React', 'Redux', 'Node', 'MongoDB']
print("Number of Web technologies:", len(web_techs))  # 7
print("Countries:", countries)  # ['Finland', 'Estonia', 'Denmark', 'Sweden', 'Norway']
print("Number of countries:", len(countries))  # 5

# Lists with Different Data Types
# not naming it list - list is a built-in function
mixed_list = ["Kaneeza", 25, True, {"country": "Pakistan", "city": "Sukkur"}]
print(mixed_list)  # ['Kaneeza', 25, True, {'country': 'Pakistan', 'city': 'Sukkur'}]
