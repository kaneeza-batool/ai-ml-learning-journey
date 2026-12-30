# Day 3 Exercises - Slope and Distance

# 8. Calculate the slope, x-intercept and y-intercept of y = 2x - 2
m = 2  # slope
c = -2  # y-intercept
x_intercept = -c / m
print("Slope:", m)  # Slope: 2
print("X-intercept:", x_intercept)  # X-intercept: 1.0
print("Y-intercept:", c)  # Y-intercept: -2

# 9. Slope is m = (y2 - y1) / (x2 - x1). Find the slope and Euclidean distance between point (2, 2) and point (6, 10)
x1 = 2
y1 = 2
x2 = 6
y2 = 10
slope = (y2 - y1) / (x2 - x1)
euclidean_distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print("Slope:", slope)  # Slope: 2.0
print("Euclidean distance:", euclidean_distance)  # Euclidean distance: 8.94427190999916

# 10. Compare the slopes in tasks 8 and 9
print(m == slope)  # True - both slopes are 2

# 11. Calculate the value of y (y = x^2 + 6x + 9). Try different x values and find at what x value y is 0
x = 0
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # x = 0 y = 9
x = 1
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # x = 1 y = 16
x = -1
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # x = -1 y = 4
x = -2
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # x = -2 y = 1
x = -3
y = x**2 + 6 * x + 9
print("x =", x, "y =", y)  # x = -3 y = 0 - y is 0 when x is -3, because y = (x + 3)^2
