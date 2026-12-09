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
- A string is a sequence of characters, so it can be unpacked: `a, b, c, d, e, f = "Python"` (need one variable per character)
- Indexing starts at 0: `language[0]` → `P`; the last character is `language[len(language) - 1]`

## Files
- `creating_strings.py` – single and multiline strings, concatenation, `len()`
- `escape_sequences.py` – `\n`, `\t`, `\\`, quotes
- `string_formatting.py` – `%`, `.format()` and f-strings
- `strings_as_sequences.py` – unpacking characters and accessing them by index

## Still to do
- Strings as sequences: negative indexing, slicing, reversing, skipping characters
- String methods (`upper()`, `split()`, `replace()`, `find()`, ...)
- Day 4 exercises
