# Notes for Claude

This repo is a personal Python learning log. The owner often works from a phone
(Claude app → Code), pasting code they wrote and asking you to add it.

## Where files go

| What | Folder | Naming |
| :--- | :--- | :--- |
| Book exercises | `practice/book questions/<topic>/` | `N-short-name.py` (next number in that folder, e.g. `5-name-cases.py`) |
| String drills | `practice/string/` | `NN-st.py` |
| Playlist episodes | `foundations/NN-topic/exercises/` | `exNN_short_name.py` |

- If the user names a new topic, create the folder (e.g. `practice/book questions/lists/`) and start at `1-`.
- Note the space in `book questions` — quote paths in shell commands.
- Keep the user's code exactly as they wrote it unless they ask for fixes. If it has a bug, tell them and ask before changing it.

## Before committing

1. Run the file: `python3 "<path>"` and show the output in your reply.
2. Run `python3 -m compileall -q foundations practice` (same check as CI).
3. Never commit `__pycache__/` or `.pyc` files.

## Commits

- One commit per exercise.
- Commit as the owner, not as Claude. Before the first commit in a session run:
  `git config user.name "Aniket-Datta"` and
  `git config user.email "aniket.datta0333@gmail.com"`.
- No AI attribution anywhere: no `Co-Authored-By` lines, no "Generated with Claude"
  text, no session links, and don't mention Claude in commit messages.
- Message style (match history):
  - `Add book practice: <topic> <short name>` — e.g. `Add book practice: variables famous quote 2`
  - `Add Episode NN exercise N`
- Push when done. Pushing to your `claude/...` branch is fine: the
  `auto-merge-claude` workflow checks it and merges it into `main` automatically.
  Do not open a pull request unless asked.
