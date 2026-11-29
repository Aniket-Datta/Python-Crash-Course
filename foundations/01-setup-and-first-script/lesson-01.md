# 🚀 Lesson 01 — Set Up Python and Write Your First Script

*One small program, running on your machine, in a few minutes.*

Works on **Windows**, **macOS**, and **Linux**. Pick the commands for your system and ignore the rest.

| 🖥️ Platform | ⏱️ Time | 🎯 You'll build | 🧰 You need |
|:---:|:---:|:---:|:---:|
| Any | ~15 min | A tiny Python script | Python 3.10+ and a terminal |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. Check Python](#-1-check-python)
- [2. Know where you are](#-2-know-where-you-are)
- [3. Make a private space](#-3-make-a-private-space)
- [4. Write your first script](#-4-write-your-first-script)
- [5. What the code means](#-5-what-the-code-means)
- [6. When something goes wrong](#-6-when-something-goes-wrong)
- [7. Try these](#-7-try-these)
- [8. Quick check](#-8-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer** — the language itself
- **A terminal** — PowerShell or Command Prompt on Windows, Terminal on macOS, any terminal on Linux
- **A plain-text editor** — VS Code, IDLE, Notepad, or whatever you like

> [!TIP]
> You do not need to know everything first. Follow the steps, run the code, then play with it.

---

## 🔍 1. Check Python

Open your terminal and run the command for your system:

| System | Command |
|:---|:---|
| Windows | `python --version` or `py --version` |
| macOS | `python3 --version` |
| Linux | `python3 --version` |

A reply like `Python 3.12.4` is perfect. Anything **3.10 or newer** works.

If the command is not found, install Python from <https://www.python.org/downloads/>. On Windows, if a store page opens, try `py`. On Linux, install `python3` with your package manager. **Restart the terminal** after installing.

---

## 📍 2. Know where you are

A terminal is always inside a folder. Python looks there when you give it a file name like `main.py`.

| System | Show current folder | Move to a folder |
|:---|:---|:---|
| Windows PowerShell | `Get-Location` | `Set-Location <folder>` |
| Windows Command Prompt | `cd` | `cd <folder>` |
| macOS / Linux | `pwd` | `cd <folder>` |

Move into the folder where you want to keep this lesson before continuing.

> [!TIP]
> Press **Tab** to finish a name and the **Up arrow** to repeat a command.

---

## 🧪 3. Make a private space

A **virtual environment** is a small folder that keeps this project's packages away from other projects. We will call it `.venv`.

| System | Create | Turn on |
|:---|:---|:---|
| macOS / Linux | `python3 -m venv .venv` | `source .venv/bin/activate` |
| Windows PowerShell | `python -m venv .venv` | `.\.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `python -m venv .venv` | `.venv\Scripts\activate.bat` |

When it works, `(.venv)` appears at the start of your prompt. To leave it later:

```text
deactivate
```

> [!NOTE]
> If Windows blocks activation, skip it and run the file directly: `.venv\Scripts\python.exe main.py`

---

## ✍️ 4. Write your first script

Create a file named `main.py` and put this inside:

```python
# My first Python script
print("Hello from Python!")

language = "Python"
level = 1

print("Language:", language)
print(f"Level: {level}")
print(f"Next: level {level + 1}")

minutes = 5
print(f"That is {minutes * 60} seconds.")
```

Run it from the same folder:

| System | Command |
|:---|:---|
| Windows | `python main.py` |
| macOS / Linux | `python3 main.py` |

You should see:

```text
Hello from Python!
Language: Python
Level: 1
Next: level 2
That is 300 seconds.
```

Change a value and run it again. **That is how you learn.**

---

## 🧠 5. What the code means

| Piece | Meaning |
|:---|:---|
| `# ...` | A note for people. Python ignores it. |
| `print(...)` | Shows something on the screen. |
| `language = "Python"` | Stores text under the name `language`. That is a **variable**. |
| `level = 1` | Stores a number. |
| `f"Next: level {level + 1}"` | An **f-string**. Python works out the part in `{}` first. |
| `minutes * 60` | Multiplies two numbers. |
| `=` | Means "store this value," not "is equal to." |

---

## 🛠️ 6. When something goes wrong

| Message | What it usually means | Try this |
|:---|:---|:---|
| `command not found` / `'python' is not recognized` | Python was not found | Try the other command in step 1, or reinstall |
| Store page opens | A Windows shortcut is in the way | Use `py` |
| `can't open file 'main.py'` | You are in the wrong folder | Check `pwd` or `Get-Location` |
| `SyntaxError` | A typo, often a missing quote | Look at the line number shown |
| `NameError` | A name is misspelled or was not created | Check the spelling |

> [!IMPORTANT]
> Read the **last line** of an error first. It usually points to the exact problem.

---

## 🎯 7. Try these

1. Make `language` your name.
2. Add `score = 10` and print it.
3. Print `level * 100`.
4. Create one typo on purpose, run the file, read the error, then fix it.

---

## ✅ 8. Quick check

- [ ] My Python version is 3.10 or newer
- [ ] I am in the folder that contains `main.py`
- [ ] The script prints my own text
- [ ] I can explain `print()`, a variable, and an f-string

---

**Next up:** Lesson 02 — variables and types, where you meet the different kinds of values Python can hold.

*You wrote a program. Keep going.*
