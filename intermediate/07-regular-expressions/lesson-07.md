# 🔍 Module 07 — Regular Expressions

*Find, check and replace text by its pattern.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~30 min | Intermediate | Matching text patterns | `re.search`, `re.findall`, `re.fullmatch`, `re.sub`, `re.split` |

---

## 1. Search for a pattern

`re.search` returns a match object, or `None` if nothing is found:

```python
import re

match = re.search(r"\d+", "Room 42 is open")
if match:
    print(match.group())   # 42
```

Write patterns as raw strings (`r"..."`) so Python leaves the backslashes alone.

## 2. Pattern building blocks

| Pattern | Matches |
|:---|:---|
| `\d` | one digit |
| `\w` | one letter, digit or underscore |
| `\s` | one space, tab or newline |
| `.` | any character except a newline (`\.` is a real dot) |
| `[aeiou]` | one character from the set |
| `[^aeiou]` | one character **not** in the set |
| `+` / `*` / `?` | one or more / zero or more / optional |
| `{3}` / `{2,4}` | exactly 3 / 2 to 4 times |
| `^` / `$` | start / end of the text |
| `\b` | the edge of a word |
| `cat\|dog` | cat or dog (type a plain `\|` in your code) |

## 3. Find every match

```python
import re

text = "Pens 10, books 45, bags 900"
print(re.findall(r"\d+", text))   # ['10', '45', '900']
```

The results are strings, so use `int()` before doing maths.

## 4. Check the whole text

`re.fullmatch` only matches if the **entire** text fits the pattern:

```python
import re

print(bool(re.fullmatch(r"\d{4}", "2024")))    # True
print(bool(re.fullmatch(r"\d{4}", "2024a")))   # False
```

## 5. Groups

Parentheses capture parts of a match. `?P<name>` gives a group a name:

```python
import re

match = re.search(r"(\d+)-(\d+)", "Pages 12-30")
print(match.group(1), match.group(2))   # 12 30

match = re.search(r"(?P<user>\w+)@(?P<site>\w+)", "asha@example")
print(match.group("user"))   # asha
```

With two or more groups, `findall` returns a list of tuples.

## 6. Replace and split

```python
import re

print(re.sub(r"\d", "#", "PIN 1234"))       # PIN ####
print(re.split(r"[,;]\s*", "a, b;c"))       # ['a', 'b', 'c']
```

## 7. Ignore upper and lower case

```python
import re

print(re.findall(r"python", "Python python", re.IGNORECASE))   # ['Python', 'python']
```

---

## 🎯 Try these

1. Find the first number in a sentence.
2. Find every word that starts with a capital letter.
3. Check that a PIN is exactly 4 digits.
4. Replace every digit in a text with `*`.

## ✅ Quick check

- `search` finds the first match, `findall` finds all, `fullmatch` checks the whole text.
- `search` can return `None`, so check before calling `.group()`.
- `( )` captures a part; `sub` replaces and `split` cuts by pattern.
