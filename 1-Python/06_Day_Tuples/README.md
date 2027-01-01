# Day 6 – Tuples

## Key takeaways
- A tuple is an ordered, unchangeable (immutable) collection: `("banana", "orange")`; an empty one is `()` or `tuple()`
- `len()`, indexing, slicing and `in` work the same way as with lists
- Slicing a tuple returns a new tuple: `fruits[1:3]` → `('orange', 'mango')`
- Changing an item directly gives a `TypeError` – change the tuple to a list with `list()`, modify it, then change it back with `tuple()`
- Joining: `tuple1 + tuple2` returns a new tuple
- Unpacking: `*siblings, mother, father = family_members` – `*siblings` collects the remaining items into a list, not a tuple
- A single item can't be removed from a tuple, but `del fruits` deletes the whole tuple

## Mistakes I made
- Printed `fruits` after `del fruits` → `NameError`, the variable doesn't exist any more
- Wrote `food_stuff_lt.slice()` → `AttributeError`, lists have no `slice()` method. Fix: use square brackets, `food_stuff_lt[start:stop]`

## Files
- `creating_tuples.py` – `tuple()`, `()`, `len()`
- `accessing_tuple_items.py` – positive and negative indexing, slicing
- `working_with_tuples.py` – changing to a list and back, checking items, joining, deleting

## Exercises
- `exercises/siblings_and_family.py` – Level 1, 1–5 and Level 2, 1: creating, joining, `len()`, modifying, unpacking
- `exercises/food_stuff.py` – Level 2, 2–6: joining, changing to a list, slicing, deleting
- `exercises/nordic_countries.py` – Level 2, 7: checking items with `in`
