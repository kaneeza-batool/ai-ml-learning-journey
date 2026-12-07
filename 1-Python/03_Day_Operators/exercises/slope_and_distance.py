# Calculating the slope, x-intercept and y-intercept of y = 2x -2
m = 2  # slope
c = -2  # y_intercept
x_intercept = -c / m
print("Slope:", m)
print("X-intercept:", x_intercept)
print("Y-intercept:", c)

# Calculating the slope and Euclidean distance between point (2, 2) and point (6, 10)
x1 = 2
y1 = 2
x2 = 6
y2 = 10
slope = (y2 - y1) / (x2 - x1)
euclidean_distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print("Slope:", slope)
print("Euclidean distance:", euclidean_distance)

#Comparing m and slope
print(m == slope)

# Calculating the value of y (y = x^2 + 6x + 9) for different x values
x = 0
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # 9
x = 1
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # 16
x = -1
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # 4
x = -2
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # 1
x = -3
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # 0 -> y is 0 when x is -3, because y = (x + 3)^2
