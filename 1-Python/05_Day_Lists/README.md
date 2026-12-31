# Day 5 – Lists

## Key takeaways
- A list is an ordered, changeable collection: `["banana", "orange"]`; an empty one is `[]` or `list()`
- A list can hold different data types together: strings, numbers, booleans, even dictionaries
- Indexing works like strings: `fruits[0]` is the first item, `fruits[-1]` is the last
- Unpacking: `first, second, *rest = items` – `*rest` collects the remaining items into a list
- Slicing: `list[start:stop:step]` returns a new list – the stop index is not included
  - `fruits[1:3]` → `['orange', 'mango']`, `fruits[::2]` → every second item, `fruits[::-1]` → reversed
- `in` checks if an item is in a list: `"banana" in fruits` → `True`
- Changing a list:

  | Kind | How |
  | --- | --- |
  | Changing an item | `fruits[0] = "avocado"` |
  | Adding | `append(item)` adds to the end, `insert(index, item)` adds at an index |
  | Removing | `remove(item)` by value, `pop(index)` by index (last item if no index), `del fruits[index]` by index or range |
  | Emptying | `clear()` empties the list, `del fruits` deletes the list completely |

- `list2 = list1` is not a copy, both names point to the same list – use `list1.copy()`
- Joining: `list1 + list2` returns a new list, `list1.extend(list2)` changes `list1`
- `count(item)` gives how many times an item appears, `index(item)` gives the index of the first match
- `reverse()` and `sort()` change the original list; `sorted(list)` returns a new one and leaves the original alone
- `sort(reverse=True)` sorts in descending order, `reverse()` only flips the current order

## Mistakes I made
- Wrote `fruits[-3]` instead of `fruits[-3:]` – without the `:` it gives one item (`orange`), not a list
- Named `fruits[::2]` `orange_and_lemon`, but it starts at index 0, so it gives `['banana', 'mango']`
- Named a list `list` again – it's a built-in function, and `list()` stops working after that
- `len(items) / 2` gives a float, and an index must be an integer → `TypeError`. Fix: `len(items) // 2`
- Printed `last_index` instead of `last_item` – the index, not the item
- Wrote `extends()` instead of `extend()` → `AttributeError`
- `full_stack = front_end.extend(back_end)` gives `None` – `extend()` changes `front_end` itself and returns nothing

## Files
- `creating_lists.py` – `list()`, `[]`, `len()`, different data types
- `accessing_list_items.py` – positive and negative indexing, unpacking, slicing
- `modifying_lists.py` – changing, checking, adding, inserting, removing and clearing items
- `copying_and_joining_lists.py` – `copy()`, joining with `+` and `extend()`
- `counting_and_sorting_lists.py` – `count()`, `index()`, `reverse()`, `sort()`, `sorted()`

## Exercises
- `exercises/list_basics.py` – 1–5: creating lists, `len()`, first, middle and last item
- `exercises/it_companies.py` – 6–25: modifying, adding, joining into a string, sorting, slicing, removing
- `exercises/joining_stacks.py` – 26–27: joining, copying, inserting
- `exercises/student_ages.py` – Level 2, 1: min, max, median, average, range
- `exercises/splitting_countries.py` – Level 2, 2–4: middle items, halves, unpacking (uses the list in `exercises/countries.py`)
