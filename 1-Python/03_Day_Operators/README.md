# Day 3 – Operators

## Key takeaways
- **Arithmetic:** `+ - * / % // **`
  - `/` always gives a float (`4 / 2` → `2.0`), `//` drops the decimal (`7 // 2` → `3`)
  - `%` gives the remainder – `n % 2 == 0` means `n` is even
- **Comparison:** `> < >= <= == !=` always give `True` or `False`
  - `is` checks if two things are the same object, `==` checks if they have the same value
  - `in` / `not in` check if something is inside a string or list (case sensitive)
- **Logical:** `and` needs both sides True, `or` needs one side True, `not` flips the result

## Mistakes I made
- `"a in an: " "a" in "an"` – a missing comma joined the two strings, so it printed `False`. Fix: `print("a in an:", "a" in "an")`
- Used `r` instead of `radius` in the circle formula → `NameError`
- Slope needs brackets: `(y2 - y1) / (x2 - x1)`, not `y2 - y1 / x2 - x1`
- `int("9.8")` fails – use `int(float("9.8"))`
- Don't name a variable `sum` – it's a built-in function

## Files
- `arithmetic_operators.py`
- `comparison_operators.py`
- `logical_operators.py`

## Exercises
- `exercises/geometry.py` – 4–7: area and perimeter of a triangle, rectangle and circle
- `exercises/slope_and_distance.py` – 8–11: slope, intercepts, Euclidean distance, and `y = x² + 6x + 9` (y is 0 when x = -3)
- `exercises/strings_and_comparisons.py` – 12–20: `in`, `and`, even check, type comparisons
- `exercises/weekly_pay.py` – 21: hours × rate
- `exercises/seconds_lived.py` – 22: years → seconds
- `exercises/powers_table.py` – 23: table of n, n², n³
