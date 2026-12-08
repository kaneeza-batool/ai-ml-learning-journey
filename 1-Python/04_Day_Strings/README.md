# Day 4 – Strings (in progress)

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

## Files
- `creating_strings.py` – single and multiline strings, concatenation, `len()`
- `escape_sequences.py` – `\n`, `\t`, `\\`, quotes
- `string_formatting.py` – `%`, `.format()` and f-strings

## Still to do
- Strings as sequences: unpacking, indexing, slicing, reversing, skipping characters
- String methods (`upper()`, `split()`, `replace()`, `find()`, ...)
- Day 4 exercises
