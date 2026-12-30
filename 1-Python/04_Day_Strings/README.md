# Day 4 – Strings

## Key takeaways
- A string is text inside quotes: `"Hello"` or `'Hello'`; `"""..."""` makes a multiline string
- `+` joins strings together (concatenation): `first_name + " " + last_name`
- `len()` gives the number of characters, spaces included
- Escape sequences: `\n` new line, `\t` tab, `\\` backslash, `\'` and `\"` quotes
- Three ways to format strings:
  - Old style: `"I am %s" % name` (`%s` string, `%d` integer, `%.2f` float with 2 decimals)
  - `.format()`: `"I am {}".format(name)`
  - f-string: `f"I am {name}"` – the easiest one
- `:.2f` limits a number to 2 digits after the decimal point
- A string is a sequence of characters, so it can be unpacked: `a, b, c, d, e, f = "Python"` (need one variable per character)
- Indexing starts at 0: `language[0]` → `P`; the last character is `language[len(language) - 1]`
- Negative indexing starts from the end: `language[-1]` → `n`, `language[-2]` → `o`
- Slicing: `string[start:stop:step]` – the stop index is not included
  - `language[0:3]` → `Pyt`, `language[3:]` → `hon`, `language[-3:]` → `hon`
  - Reversing: `greeting[::-1]` → `dlroW ,olleH`
  - Skipping: `language[0::2]` → `Pto` (every second character)
- String methods need `()` to run: `challenge.capitalize()`
- String methods by what they do:

  | Kind | Methods |
  | --- | --- |
  | Changing case | `capitalize()`, `title()`, `swapcase()` |
  | Counting, start and end | `count()`, `startswith()`, `endswith()` |
  | Finding text | `find()` / `rfind()` return `-1` if not found, `index()` / `rindex()` raise a `ValueError` |
  | Checking content (return `True`/`False`) | `isalnum()`, `isalpha()`, `isdecimal()`, `isdigit()`, `isnumeric()`, `isidentifier()`, `islower()`, `isupper()` |
  | Changing text | `strip()`, `replace()`, `split()`, `join()`, `expandtabs()`, `format()` |

- `isdecimal()` < `isdigit()` < `isnumeric()` – each one accepts more symbols: `"²"` is a digit but not a decimal, `"½"` is only numeric
- `strip("noth")` removes any of those characters from both ends, not the word "noth"
- `split()` turns a string into a list, `join()` turns a list back into a string

## Mistakes I made
- Predicted `len(full_name)` as 13, but it is 14 – the space counts as a character
- `print(challenge.capitalize)` without `()` printed the method itself, not the result
- `capitalize()` only changes the first letter of the whole string (`Thirty days of python`) – `title()` capitalizes every word
- Created a new string in `challenge1` but called the method on `challenge` – the output was for the wrong string
- Same mistake in the exercises: used `company` when the question gave a different string (exercises 12, 22, 30)
- `company[-1]` gives the last *character*; the last *index* is `len(company) - 1`
- `sentence[31:55]` included a trailing space – the stop index is not included, so it had to be `54`
- Named a list `list` – it's a built-in function, like `sum`

## Files
- `creating_strings.py` – single and multiline strings, concatenation, `len()`
- `escape_sequences.py` – `\n`, `\t`, `\\`, quotes
- `string_formatting.py` – `%`, `.format()` and f-strings
- `strings_as_sequences.py` – unpacking, indexing, slicing, reversing, skipping characters
- `string_methods.py` – all 24 string methods from the course

## Exercises
- `exercises/joining_and_case.py` – 1–8: concatenation, `len()`, `upper()`, `lower()`, `capitalize()`, `title()`, `swapcase()`
- `exercises/indexing_and_slicing.py` – 9, 15–19: slicing, indexing, acronyms
- `exercises/finding_text.py` – 10, 20–29, 31: `find()`, `index()`, `rfind()`, `rindex()`, `startswith()`, `endswith()`, `isidentifier()`
- `exercises/changing_text.py` – 11–14, 30, 32: `replace()`, `split()`, `strip()`, `join()`
- `exercises/printing_and_formatting.py` – 33–36: `\n`, `\t`, string formatting

