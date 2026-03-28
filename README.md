# Python Concepts Practiced

This folder contains beginner-friendly scripts that practice core Python data types and operations.

## Files and What They Cover

### `variable.py`
Concepts learned:
- Variable assignment and printing values
- Swapping variables in one line: `x, y = y, x`
- String concatenation with `+`
- Object identity using `id()`
- Reference comparison using `is`
- Runtime type inspection with `type()`
- Common built-in types:
  - `int`, `float`, `str`, `bool`, `complex`
  - `list`, `tuple`, `set`, `dict`, `NoneType`

### `tuples.py`
Concepts learned:
- Tuples are immutable (cannot be changed after creation)
- Tuples are often faster than lists for fixed data
- Tuple creation syntax:
  - `(10)` is an `int`, not a tuple
  - `(20,)` is a single-element tuple
- Accessing tuple elements:
  - Indexing (`t[2]`, `t[-1]`)
  - Slicing (`t[1:3]`)
- Tuple methods:
  - `count()` to count occurrences
  - `index()` to find first position of a value
- `len()` for tuple size

### `set.py`
Concepts learned:
- Creating sets and understanding uniqueness of elements
- Adding elements:
  - `add()` for a single element
  - `update()` for multiple iterables
- Removing elements:
  - `discard()` (safe if missing)
  - `remove()` (raises error if missing)
  - `clear()` and `del`
- Membership testing with `in`
- Set length using `len()`
- Difference between `{}` (dict) and `set()` (empty set)
- Set operations:
  - Union: `|` or `.union()`
  - Intersection: `&` or `.intersection()`
  - Disjoint check: `.isdisjoint()`
  - Subset/superset checks: `<=`, `<`, `>=`, `>`

### `dictionary.py`
Concepts learned:
- Creating dictionaries with key-value pairs
- Accessing values with:
  - `d[key]` (raises error if key missing)
  - `d.get(key)` (returns `None` if missing)
  - `d.get(key, default)` (returns default if missing)
- Adding and updating dictionary entries
- Dictionary size with `len()`
- Removing items:
  - `pop(key)` returns removed value
  - `del d[key]` removes key directly
  - `popitem()` removes and returns last inserted item

## How to Run

Open a terminal in this folder and run any file:

```bash
python variable.py
python tuples.py
python set.py
python dictionary.py
```

## Overall Learning Outcome

These scripts build a strong foundation in Python fundamentals by practicing:
- Variables and memory concepts
- Data types and type checking
- Immutable vs mutable collections
- Real-world operations on tuples, sets, and dictionaries
