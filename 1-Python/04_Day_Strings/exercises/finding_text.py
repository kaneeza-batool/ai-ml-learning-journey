# Day 4 Exercises - Finding Text
company = "Coding For All"
sentence = "You cannot end a sentence with because because because is a conjunction"

# 10. Check if 'Coding For All' contains the word 'Coding' using index, find or other methods
print(company.find("Coding"))  # 0 
print("Coding" in company)  # True

# 20. Use index to find the position of the first occurrence of 'C' in 'Coding For All'
print(company.index("C"))  # 0

# 21. Use index to find the position of the first occurrence of 'F' in 'Coding For All'
print(company.index("F"))  # 7

# 22. Use rfind to find the position of the last occurrence of 'l' in 'Coding For All People'
print("Coding For All People".rfind("l"))  # 19

# 23. Use index or find to find the position of the first occurrence of 'because' in the sentence
print(sentence.index("because"))  # 31

# 24. Use rindex to find the position of the last occurrence of 'because' in the sentence
print(sentence.rindex("because"))  # 47

# 25. Slice out the phrase 'because because because' from the sentence
print(sentence[31:54])  # because because because

# 26. Find the position of the first occurrence of 'because' in the sentence (same as 23)
print(sentence.index("because"))  # 31

# 27. Slice out the phrase 'because because because' from the sentence (same as 25)
# Another way - find the indexes instead of counting them
start = sentence.index("because")  # 31
end = sentence.rindex("because") + len("because")  # 47 + 7 = 54
print(sentence[start:end])  # because because because

# 28. Does 'Coding For All' start with the substring 'Coding'?
print(company.startswith("Coding"))  # True

# 29. Does 'Coding For All' end with the substring 'coding'?
print(company.endswith("coding"))  # False 

# 31. Which of these returns True for isidentifier(): '30DaysOfPython' or 'thirty_days_of_python'?
print("30DaysOfPython".isidentifier())  # False 
print("thirty_days_of_python".isidentifier())  # True
