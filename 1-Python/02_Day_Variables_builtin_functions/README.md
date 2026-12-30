# Day 2 – Variables and Built-in Functions

## Key takeaways
- A variable stores a value: `first_name = "Kaneeza"`
- Several variables can be declared in one line: `a, b, c = 1, 2, 3`
- Built-in functions are ready to use: `len()`, `type()`, `int()`, `float()`, `str()`, `list()`, `input()`, `help()`
- Type casting converts between types: `float(10)` → `10.0`, `int(9.81)` → `9`, `list("abc")` → `['a', 'b', 'c']`
- `input()` always returns a string, so wrap it in `int()` to get a number

## Mistakes I made
- `int("10.6")` fails because of the decimal – convert to float first: `int(float("10.6"))`

## Files
- `variables.py` – declaring and printing variables
- `builtin_functions.py` – `len()` and `help("keywords")`
- `casting.py` – converting between types
- `user_input.py` – taking input from the user

## Exercises
- `exercises/arithmetic.py` – Level 2, 4: arithmetic on `num_one` and `num_two`
- `exercises/circle.py` – Level 2, 5: area and circumference of a circle
- `exercises/user_details.py` – Level 2, 6: first name, last name, country and age from `input()`
