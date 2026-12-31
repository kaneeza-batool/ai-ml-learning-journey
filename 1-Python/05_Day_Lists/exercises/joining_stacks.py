# Day 5 Exercises - Joining and Copying Lists
front_end = ["HTML", "CSS", "JS", "React", "Redux"]
back_end = ["Node", "Express", "MongoDB"]

# 26. Join front_end and back_end
joined_list = front_end + back_end
# ['HTML', 'CSS', 'JS', 'React', 'Redux', 'Node', 'Express', 'MongoDB']
print(joined_list)

# Another way - extend() changes front_end itself and returns None, so don't assign its result
front_end.extend(back_end)
# ['HTML', 'CSS', 'JS', 'React', 'Redux', 'Node', 'Express', 'MongoDB']
print(front_end)

# 27. Copy the joined list into a variable named full_stack, then insert Python and SQL after Redux
full_stack = joined_list.copy()
full_stack.insert(5, "Python")  # Redux is at index 4
full_stack.insert(6, "SQL")
# ['HTML', 'CSS', 'JS', 'React', 'Redux', 'Python', 'SQL', 'Node', 'Express', 'MongoDB']
print(full_stack)
