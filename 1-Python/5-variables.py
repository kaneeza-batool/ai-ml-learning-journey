# variables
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

# printing the values stored in the variables
print("First name:", first_name)
print("First name length:", len(first_name))
print("Last name:", last_name)
print("Last name length:", len(last_name))
print("Country:", country)
print("City:", city)
print("Age:", age)
print("Married:", is_married)
print("Skills:", skills)
print("Personal information:", personal_info)

# declaring multiple variables in a line
first_name, last_name, country, age, is_married = (
    "Kaneeza",
    "Batool",
    "Pakistan",
    98,
    False,
)
print(first_name, last_name, country, age, is_married)
print("First name:", first_name)
print("Last name:", last_name)
print("Country:", country)
print("Age:", age)
print("Married:", is_married)

num_one = 5
num_two = 4

total = num_one + num_two
diff = num_two - num_one
product = num_one * num_two
division = num_two / num_one
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two
radius = 30
area_of_circle = 3.14 * (radius **2)   # Pi r**2
circum_of_circle =  2 * 3.14 * radius 
radius = int(input("Enter a radius: "))
area_of_circle = 3.14 * (radius **2)


first_name = input("First name: ")
last_name = input("Last name: ")
country = input("Country: ")
age = int(input("age: "))


