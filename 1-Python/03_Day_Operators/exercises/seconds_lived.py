# Day 3 Exercises - Seconds Lived

# 22. Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live
years = int(input("Enter number of years you have lived: "))
seconds_lived = years * 365 * 24 * 60 * 60
print("You have lived for", seconds_lived, "seconds.")  # You have lived for 3153600000 seconds. for 100 years
