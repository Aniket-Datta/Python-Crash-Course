# 🗓 Module 05 — Dates and Times

*Work with real dates using the datetime module.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~25 min | Intermediate | Dates, differences, formatting | `datetime`, `date`, `timedelta`, `strftime` |

---

## 1. Today's date

```python
from datetime import date

today = date.today()
print(today)        # e.g. 2024-05-01
print(today.year, today.month, today.day)
```

## 2. Build a specific date or time

```python
from datetime import date, datetime

birthday = date(2000, 6, 15)
meeting = datetime(2024, 5, 1, 14, 30)   # year, month, day, hour, minute
print(birthday)
print(meeting)
```

## 3. Differences with timedelta

Subtracting two dates gives a `timedelta`:

```python
from datetime import date, timedelta

start = date(2024, 1, 1)
end = date(2024, 12, 31)
print((end - start).days)        # 365

later = start + timedelta(days=30)
print(later)                     # 2024-01-31
```

## 4. Format dates with strftime

`strftime` turns a date into text using codes:

```python
from datetime import date

d = date(2024, 5, 1)
print(d.strftime("%d/%m/%Y"))    # 01/05/2024
print(d.strftime("%A"))          # Wednesday
print(d.strftime("%B %d, %Y"))   # May 01, 2024
```

Common codes: `%Y` year, `%m` month, `%d` day, `%A` weekday, `%B` month name.

## 5. Parse text into a date with strptime

```python
from datetime import datetime

d = datetime.strptime("2024-05-01", "%Y-%m-%d")
print(d.year)   # 2024
```

---

## 🎯 Try these

1. Print today's date and its year.
2. Build a date for your birthday and print the weekday with `%A`.
3. Find how many days between two dates.
4. Add 100 days to a date with `timedelta`.

## ✅ Quick check

- `date.today()` is now; `date(y, m, d)` builds one.
- `date2 - date1` gives a `timedelta`; read `.days`.
- `strftime` formats to text; `strptime` parses text to a date.
