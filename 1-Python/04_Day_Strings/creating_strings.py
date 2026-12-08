# Strings
letter = "P"
print(letter)
print(len(letter))  # 1

greeting = "Hello, World!"
print(greeting)
print(len(greeting))  # 13

sentence = "I hope you are enjoying 30 days of Python Challenge"
print(sentence)

# Multiline strings
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)

# Another way of doing the same thing
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)

# String concatenation
first_name = "Kaneeza"
last_name = "Batool"
space = " "
full_name = first_name + space + last_name
print(full_name)  # Kaneeza Batool

# Checking the length of a string using len() built-in function
print(len(first_name))  # 7
print(len(last_name))  # 6
print(len(first_name) > len(last_name))  # True
print(len(full_name))  # 13
