# Python-Crash-Course

A hands-on playlist for learning Python by writing small programs and building a few real things. Each folder is one episode: short exercises in `foundations/`, longer builds in `projects/`, and environment notes in `toolkit/`.

Nothing here is a transcript — write your own versions, break them, fix them, and keep the notes that actually helped.

## Layout

```text
.
├── foundations/   # short exercises, one idea per folder
├── projects/      # multi-file builds
├── toolkit/       # environment, editor and git notes
└── LICENSE        # MIT license
```

## Track 1 - Foundations

| Done | # | Episode | What you practice |
|:----:|:-:|---------|-------------------|
| [ ] | 01 | Setup & first script | Running code, printing, basic syntax |
| [ ] | 02 | Variables & types | Strings, numbers, booleans, formatting |
| [ ] | 03 | Lists | Indexing, changing and organizing values |
| [ ] | 04 | List operations | `for` loops, `range()`, slices, comprehensions |
| [ ] | 05 | Conditionals | `if` / `elif` / `else`, comparisons |
| [ ] | 06 | Dictionaries | Key-value data and iteration |
| [ ] | 07 | Input & `while` | Prompts, validation, controlled loops |
| [ ] | 08 | Functions | Arguments, return values, scope |
| [ ] | 09 | Classes | Attributes, methods, small object models |
| [ ] | 10 | Files & exceptions | Reading/writing files, `try` / `except` |
| [ ] | 11 | Testing | `unittest`, keeping behavior honest |

## Track 2 - Builds

| Done | # | Project | What you practice |
|:----:|:-:|---------|-------------------|
| [ ] | 12 | Arcade game | Game loop, state, input, scoring |
| [ ] | 13 | Data visualization | Generating data, charts, plotting libraries |
| [ ] | 14 | Data from the web | CSV/JSON, HTTP calls, APIs |
| [ ] | 15 | Web app | Routes, templates, accounts, deployment |

## Running things

Use the interpreter you set up in `toolkit/`:

```powershell
python --version
cd foundations/02-variables-and-types
python main.py
```

If an episode needs extra packages, keep a `requirements.txt` inside that folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## House rules

- One idea per folder; scripts in a folder should run on their own.
- Keep dependencies and setup notes next to the project that needs them, not at the root.
- Add a short `README.md` to any folder that needs explanation.
- Tick a box only when the episode actually runs, not when it is started.

## License

MIT — see [LICENSE](LICENSE). Use the code, keep the notice, build something.
