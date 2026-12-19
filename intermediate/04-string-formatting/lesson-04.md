# ✨ Module 04 — String Formatting

*Control exactly how text and numbers appear.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~25 min | Intermediate | Aligning and formatting output | f-strings, format specs, `join`, `split` |

---

## 1. f-string basics

```python
name = "Asha"
age = 20
print(f"{name} is {age}.")
```

## 2. Number formatting

Put a format spec after a colon inside the braces:

```python
pi = 3.14159
print(f"{pi:.2f}")     # 3.14  (2 decimal places)
print(f"{1000000:,}")  # 1,000,000  (thousands separator)
print(f"{0.25:.0%}")   # 25%  (percent)
```

## 3. Width and alignment

```python
print(f"{'left':<10}|")    # left      |
print(f"{'right':>10}|")   #      right|
print(f"{'mid':^10}|")     #    mid    |
print(f"{42:03}")          # 042  (pad numbers with zeros)
```

## 4. join and split

```python
words = ["a", "b", "c"]
print("-".join(words))     # a-b-c

sentence = "one two three"
print(sentence.split())    # ['one', 'two', 'three']
```

## 5. Multiline strings

Triple quotes keep line breaks:

```python
text = """Line 1
Line 2"""
print(text)
```

---

## 🎯 Try these

1. Print a float to 2 decimal places.
2. Print a big number with thousands separators.
3. Right-align a word in a width of 12.
4. Join a list of words with commas.

## ✅ Quick check

- `{value:.2f}` fixes decimals, `{value:,}` adds separators, `{value:.0%}` percent.
- `<`, `>`, `^` align; a number before the type sets the width.
- `"sep".join(list)` and `text.split()` move between list and text.
