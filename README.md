# 🐍 Python-Crash-Course

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-brightgreen?style=for-the-badge)](LICENSE)
[![Episodes](https://img.shields.io/badge/Episodes-15-blue?style=for-the-badge)](#-episode-details)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=for-the-badge)](#-contributing)

A practical Python playlist built around small exercises and four larger builds — meant to be typed, run, broken, and fixed rather than read straight through.

## 📋 Table of Contents

- [Overview](#-overview)
- [Playlist Map](#-playlist-map)
- [Getting Started](#-getting-started)
- [Prerequisites](#-prerequisites)
- [Usage](#-usage)
- [Episode Details](#-episode-details)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)

## 🎯 Overview

| Metric              | Count |
| ------------------- | ----: |
| **Episodes**        |    15 |
| **Foundations**     |    11 |
| **Builds**          |     4 |
| **Support folders** |     1 |
| **Python version**  | 3.10+ |

This repository is a step-by-step practice map. The first track keeps each idea in its own short folder; the second track turns those ideas into larger projects. Every folder stands on its own, so you can jump around without following a strict order.

## 🗺 Playlist Map

```text
Track 1 - Foundations        → 11 episodes (setup → testing)
  01 Setup & first script    → running code, printing, syntax
  02 Variables & types       → strings, numbers, booleans
  03 Lists                   → indexing and organizing values
  04 List operations         → loops, ranges, slices
  05 Conditionals            → if / elif / else logic
  06 Dictionaries            → key-value data
  07 Input & while           → prompts and validation
  08 Functions               → arguments and return values
  09 Classes                 → attributes and methods
  10 Files & exceptions      → file I/O and error handling
  11 Testing                 → keeping behavior honest

Track 2 - Builds             → 4 projects (arcade → web app)
  12 Arcade game             → game loop, state, scoring
  13 Data visualization      → generating data and charts
  14 Data from the web       → CSV, JSON, HTTP calls
  15 Web app                 → routes, templates, accounts

toolkit/                     → environment and git notes
```

## 🚀 Getting Started

```text
git clone https://github.com/Aniket-Datta/Python-Crash-Course.git
cd Python-Crash-Course
```

Create a private environment:

| System | Create | Activate |
| :--- | :--- | :--- |
| Windows PowerShell | `python -m venv .venv` | `.\.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `python -m venv .venv` | `.venv\Scripts\activate.bat` |
| macOS / Linux | `python3 -m venv .venv` | `source .venv/bin/activate` |

Run a script once you add one:

| System | Command |
| :--- | :--- |
| Windows | `python foundations/02-variables-and-types/main.py` |
| macOS / Linux | `python3 foundations/02-variables-and-types/main.py` |

## 📋 Prerequisites

- **Python 3.10+** ([download](https://python.org/downloads))
- **pip** (ships with Python)
- A code editor of your choice
- Optional packages for the later builds

Install the optional tooling in one go if you plan to tackle the builds:

| System | Command |
| :--- | :--- |
| Windows | `python -m pip install pytest requests matplotlib flask` |
| macOS / Linux | `python3 -m pip install pytest requests matplotlib flask` |

## ▶️ Usage

Episode folders hold a lesson file, a reference script, or a `.gitkeep` placeholder while they are empty. Write your own `main.py` (or similar) inside the folder you are working on, then run it from that folder:

```text
cd foundations/03-lists
```

| System | Command |
| :--- | :--- |
| Windows | `python main.py` |
| macOS / Linux | `python3 main.py` |

Keep any folder-specific dependencies in a `requirements.txt` next to the script that needs them.

## 📖 Episode Details

### 01 Setup & first script
Check your Python install, run a tiny script, and get comfortable with the interpreter and basic syntax.

### 02 Variables & types
Store values in names, work with strings and numbers, and format output cleanly.

### 03 Lists
Build ordered collections, read and change items, and use lists to group related values.

### 04 List operations
Walk through lists with loops, generate ranges, take slices, and try compact comprehensions.

### 05 Conditionals
Make decisions with comparisons and `if` / `elif` / `else` branches.

### 06 Dictionaries
Model key-value information and iterate over keys, values, and pairs.

### 07 Input & while
Ask for user input, validate answers, and repeat work with controlled loops.

### 08 Functions
Package repeated logic into functions with clear arguments and return values.

### 09 Classes
Group data and behavior into small objects with attributes and methods.

### 10 Files & exceptions
Read and write files, then handle failures with `try` / `except` instead of crashing.

### 11 Testing
Write small checks so you notice when a change breaks earlier behavior.

### 12 Arcade game
Put input, state, and scoring together in a simple playable loop.

### 13 Data visualization
Generate sample data and turn it into charts you can actually read.

### 14 Data from the web
Load CSV or JSON files, call an HTTP endpoint, and make sense of the response.

### 15 Web app
Connect routes and templates into a small app with basic accounts.

### Bonus: Intermediate track
Extra stdlib-only topics beyond the playlist, in `intermediate/`: modules & imports,
sets, comprehensions & generators, string formatting, dates & times, advanced OOP,
regular expressions, CSV files, decorators, collections, dataclasses, SQLite databases,
iteration tools, errors & context managers, recursion & algorithms, and files & folders.
Each module has a lesson and its own set of exercises.

## 🛠 Tech Stack

| Category   | Technologies |
| ---------- | ------------ |
| **Language** | Python 3.10+ |
| **Core**     | Built-in types, functions, classes, file I/O |
| **Testing**  | unittest, pytest |
| **Data**     | requests, matplotlib |
| **Web**      | Flask |
| **Tooling**  | Git, virtual environments |

## 📁 Project Structure

```text
Python-Crash-Course/
├── foundations/
│   ├── 01-setup-and-first-script/
│   │   ├── lesson-01.md
│   │   └── exercises/
│   │       └── ex01_first_script.py
│   ├── 02-variables-and-types/
│   ├── 03-lists/
│   ├── 04-list-operations/
│   ├── 05-conditionals/
│   ├── 06-dictionaries/
│   ├── 07-input-and-while-loops/
│   ├── 08-functions/
│   ├── 09-classes/
│   ├── 10-files-and-exceptions/
│   └── 11-testing/
├── projects/
│   ├── 01-arcade-game/
│   ├── 02-data-visualization/
│   ├── 03-data-from-the-web/
│   └── 04-web-app/
├── toolkit/
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 🤝 Contributing

Pull requests are welcome. A small, focused episode is more useful than a large one. The full guide lives in [CONTRIBUTING.md](CONTRIBUTING.md).

- Pick one folder and keep the change focused.
- Write in plain language with commands that work on Windows, macOS, and Linux.
- Add a runnable script and, when helpful, a small `exercises/` example.
- Open a pull request describing what you added and how you checked it.

## 📄 License

Licensed under MIT. The full text lives in [LICENSE](LICENSE).

## ⭐ Acknowledgements

- Built as a practice map for learning Python by writing code, not just reading it.
- Thanks to everyone who shares small, runnable examples.

---

<p align="center">
  <strong>Star the repo if this playlist helped you.</strong>
</p>
