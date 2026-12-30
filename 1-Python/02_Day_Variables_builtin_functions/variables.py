# Variables
first_name = "Kaneeza"
last_name = "Batool"
country = "Pakistan"
city = "Sukkur"
age = 98
is_married = False
skills = ["HTML", "CSS", "JS", "React", "Python"]
personal_info = {
    "firstname": "Kaneeza",
    "lastname": "Batool",
    "country": "Pakistan",
    "city": "Sukkur",
}

# Printing the Values Stored in the Variables
print("First name:", first_name)  # First name: Kaneeza
print("First name length:", len(first_name))  # First name length: 7
print("Last name:", last_name)  # Last name: Batool
print("Last name length:", len(last_name))  # Last name length: 6
print("Country:", country)  # Country: Pakistan
print("City:", city)  # City: Sukkur
print("Age:", age)  # Age: 98
print("Married:", is_married)  # Married: False
print("Skills:", skills)  # Skills: ['HTML', 'CSS', 'JS', 'React', 'Python']
# Personal information: {'firstname': 'Kaneeza', 'lastname': 'Batool', 'country': 'Pakistan', 'city': 'Sukkur'}
print("Personal information:", personal_info)

# Declaring Multiple Variables in a Line
first_name, last_name, country, age, is_married = "Kaneeza", "Batool", "Pakistan", 98, False
print(first_name, last_name, country, age, is_married)  # Kaneeza Batool Pakistan 98 False
print("First name:", first_name)  # First name: Kaneeza
print("Last name:", last_name)  # Last name: Batool
print("Country:", country)  # Country: Pakistan
print("Age:", age)  # Age: 98
print("Married:", is_married)  # Married: False
