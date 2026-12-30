# Creating a String
letter = "P"
print(letter)  # P
print(len(letter))  # 1

greeting = "Hello, World!"
print(greeting)  # Hello, World!
print(len(greeting))  # 13

sentence = "I hope you are enjoying 30 days of Python Challenge"
print(sentence)  # I hope you are enjoying 30 days of Python Challenge

# Multiline String - using triple double quotes
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)  # prints the 3 lines

# Multiline String - another way, using triple single quotes
multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)  # prints the 3 lines

# String Concatenation
first_name = "Kaneeza"
last_name = "Batool"
space = " "
full_name = first_name + space + last_name
print(full_name)  # Kaneeza Batool

# Checking the Length of a String using len()
print(len(first_name))  # 7
print(len(last_name))  # 6
print(len(first_name) > len(last_name))  # True
print(len(full_name))  # 14 - 7 + 1 (space) + 6
