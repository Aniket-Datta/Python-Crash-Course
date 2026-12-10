# 📖 Lesson 11 — Testing

*Prove your code works now — and keep it working when you change it.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| Time | Level | You'll build | You'll use |
|:---:|:---:|:---:|:---|
| ~35 min | Beginner | A small tested function + a tested class | `assert`, `pytest`, test files, fixtures basics |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. Why test?](#-1-why-test)
- [2. Your first test with assert](#-2-your-first-test-with-assert)
- [3. Installing and running pytest](#-3-installing-and-running-pytest)
- [4. Writing a test function](#-4-writing-a-test-function)
- [5. Testing a function](#-5-testing-a-function)
- [6. What a failing test looks like](#-6-what-a-failing-test-looks-like)
- [7. Testing a class](#-7-testing-a-class)
- [8. Put it together](#-8-put-it-together)
- [9. Read the code](#-9-read-the-code)
- [10. When things break](#-10-when-things-break)
- [11. Try these](#-11-try-these)
- [12. Quick check](#-12-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** - PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** - VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> A test is small code that checks your real code. Green tests give you confidence to change things.

---

## 1. Why test?

When you change code, you might break something that used to work. Tests catch that early.

Manual testing (you run it and look):

```python
def add(a, b):
    return a + b

# manual check
print(add(2, 3))
print(add(-1, 1))
```

Output:

```text
5
0
```

That works, but you have to read the output every time. An automated test checks for you.

---

## 2. Your first test with assert

`assert` checks a condition. If it's `True`, nothing happens. If it's `False`, Python raises `AssertionError`.

```python
def add(a, b):
    return a + b

assert add(2, 3) == 5
assert add(-1, 1) == 0
assert add(0, 0) == 0
print("All checks passed!")
```

Output:

```text
All checks passed!
```

When an assertion fails:

```python
def add(a, b):
    return a + b

try:
    assert add(2, 2) == 5
except AssertionError:
    print("Test failed: expected 5")
```

Output:

```text
Test failed: expected 5
```

`assert` is the basic idea behind testing: *expected* vs *actual*.

> [!NOTE]
> `assert` is great for learning. For real projects, `pytest` gives clearer reports and more features.

---

## 3. Installing and running pytest

`pytest` is a popular third-party test tool. Install it once:

| System | Command |
|:---|:---|
| Windows | `python -m pip install pytest` |
| macOS / Linux | `python3 -m pip install pytest` |

Run tests in the current folder:

| System | Command |
|:---|:---|
| Windows | `python -m pytest` |
| macOS / Linux | `python3 -m pytest` |

Useful options:

```text
python -m pytest -v          # verbose (show each test name)
python -m pytest -q          # quiet
python -m pytest test_file.py
```

> [!TIP]
> Use `python -m pytest` (not just `pytest`) so you run it with the same Python you installed it into.

---

## 4. Writing a test function

`pytest` finds tests automatically when you follow simple naming rules:

- Test files: `test_*.py` or `*_test.py`
- Test functions: start with `test_`
- Put plain `assert` statements inside

A tiny example (save as `test_math.py`):

```python
def add(a, b):
    return a + b


def test_add():
    assert add(2, 3) == 5
```

When you run `pytest`, it collects `test_add` and reports pass/fail.

A test file can hold multiple tests:

```python
def add(a, b):
    return a + b


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, -1) == -2


def test_add_zero():
    assert add(5, 0) == 5
```

Each test should check one behavior.

---

## 5. Testing a function

A common pattern is: put your code in one file, and tests in another.

**`name_function.py`** (the code):

```python
def get_full_name(first, last):
    """Return a full name, neatly formatted."""
    full_name = f"{first} {last}"
    return full_name.title()
```

**`test_name_function.py`** (the tests):

```python
from name_function import get_full_name


def test_first_last_name():
    formatted = get_full_name("ada", "lovelace")
    assert formatted == "Ada Lovelace"


def test_first_last_name_mixed_case():
    formatted = get_full_name("ADA", "LOVELACE")
    assert formatted == "Ada Lovelace"
```

Run from the folder containing both files:

```text
python -m pytest -v
```

What pytest shows (example):

```text
test_name_function.py::test_first_last_name PASSED
test_name_function.py::test_first_last_name_mixed_case PASSED
```

> [!NOTE]
> Tests import your code just like any other module. That's why keeping code in functions/classes makes it easy to test.

---

## 6. What a failing test looks like

A failing test tells you what went wrong. That's useful.

Suppose someone changes the function and breaks it:

```python
def get_full_name(first, middle, last):
    full_name = f"{first} {middle} {last}"
    return full_name.title()
```

Now the old test calls `get_full_name("ada", "lovelace")` (missing the middle name) and fails with a `TypeError`.

A good workflow when a test fails:

1. Read the failure message (which test, which line, what error).
2. Decide: is the test wrong, or the code wrong?
3. Fix the code (or update the test if the requirement changed).
4. Run pytest again until green.

Here is a safe way to support an optional middle name:

```python
def get_full_name(first, last, middle=""):
    """Return a full name, neatly formatted."""
    if middle:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()
```

Now this works for both cases:

```python
from name_function import get_full_name


def test_first_last_name():
    assert get_full_name("ada", "lovelace") == "Ada Lovelace"


def test_first_middle_last_name():
    assert get_full_name("ada", "lovelace", "byron") == "Ada Byron Lovelace"
```

---

## 7. Testing a class

You can test classes by creating an object and asserting on its behavior.

**`survey.py`**:

```python
class AnonymousSurvey:
    """Collect anonymous answers to a survey question."""

    def __init__(self, question):
        self.question = question
        self.responses = []

    def store_response(self, response):
        self.responses.append(response)

    def show_results(self):
        print("Survey results:")
        for response in self.responses:
            print(f"- {response}")
```

**`test_survey.py`**:

```python
from survey import AnonymousSurvey


def test_store_single_response():
    survey = AnonymousSurvey("What language did you first learn?")
    survey.store_response("Python")
    assert "Python" in survey.responses


def test_store_three_responses():
    survey = AnonymousSurvey("What language did you first learn?")
    responses = ["Python", "C", "JavaScript"]
    for response in responses:
        survey.store_response(response)

    assert len(survey.responses) == 3
    for response in responses:
        assert response in survey.responses
```

Each test creates its own fresh object, so tests don't affect each other.

> [!TIP]
> Keep tests independent. One test should not rely on another test running first.

---

## 8. Put it together

A small, complete example you can run locally.

Create a folder with these two files:

**`calculator.py`**:

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b
```

**`test_calculator.py`**:

```python
import pytest
from calculator import add, subtract, divide


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_divide():
    assert divide(9, 3) == 3


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python -m pytest -v` |
| macOS / Linux | `python3 -m pytest -v` |

Expected result:

```text
test_calculator.py::test_add PASSED
test_calculator.py::test_subtract PASSED
test_calculator.py::test_divide PASSED
test_calculator.py::test_divide_by_zero PASSED
```

`pytest.raises` checks that the right error is raised.

---

## 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `test_*.py` | pytest auto-discovers the file |
| `def test_add():` | pytest auto-discovers the test function |
| `assert add(2, 3) == 5` | Checks expected vs actual |
| `from calculator import add` | Imports the code under test |
| `pytest.raises(ValueError)` | Passes if that exception is raised |
| Each test independent | No shared state between tests |

> [!TIP]
> Name tests by behavior: `test_divide_by_zero` is clearer than `test3`.

---

## 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `pytest: command not found` / not recognized | pytest not installed in this Python | Use `python -m pytest`; install with `python -m pip install pytest` |
| `collected 0 items` | Naming doesn't match discovery rules | Name file `test_*.py` and functions `test_*` |
| `ModuleNotFoundError` when importing | Running from wrong folder or wrong name | Run pytest from the project folder; check filename/import |
| Test fails with `AssertionError` | Expected != actual | Read the diff; fix code or fix the expectation |
| One test changes another's result | Shared/global state | Create fresh objects inside each test |

A quick debug habit:

```python
def test_example():
    result = 2 + 2
    print("result is", result)  # visible with: pytest -s
    assert result == 4
```

Run with `-s` to see printed output.

---

## 11. Try these

Do these in a scratch folder.

1. Write a function `square(n)` and a test that checks `square(4) == 16`.
2. Add tests for `square(0)` and a negative number.
3. Write a function that returns a full name and test it with pytest.
4. Write a class with one method and two tests for it.
5. Write a test that expects a `ValueError` using `pytest.raises`.

---

## 12. Quick check

<details>
<summary>Show answers</summary>

1. `def square(n): return n * n` and `assert square(4) == 16`.
2. `assert square(0) == 0` and `assert square(-3) == 9`.
3. Import the function in `test_*.py` and assert on the formatted name.
4. Create a fresh object in each test and assert on attributes/return values.
5. `with pytest.raises(ValueError): divide(1, 0)`.

</details>

### You learned

- Why automated tests matter
- How `assert` works
- How to name and run pytest tests
- How to test functions and classes
- How to test for expected exceptions

**Next up:** You're done with the foundations track — build a small project using everything you learned.

---

> [!TIP]
> A good test is small, fast, and clear. When a bug appears, write a test that catches it — then fix the bug.
