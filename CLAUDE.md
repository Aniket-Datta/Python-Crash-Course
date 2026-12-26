# Notes for Claude

This repo is a personal Python learning log. The owner often works from a phone
(Claude app → Code), pasting code they wrote and asking you to add it.

## Where files go

| What | Folder | Naming |
| :--- | :--- | :--- |
| Book exercises | `practice/book questions/<topic>/` | `N-short-name.py` (next number in that folder, e.g. `5-name-cases.py`) |
| String drills | `practice/string/` | `NN-st.py` |
| Playlist episodes | `foundations/NN-topic/exercises/` | `exNN_short_name.py` |
| Intermediate track | `intermediate/NN-topic/exercises/` | `exNN_short_name.py` |

- **`practice/` is a submodule**: a separate private repo, `Aniket-Datta/practice-exercises`.
  Its files are never committed to this repo; this repo only stores a link to one of its commits.
  - In a cloud session on this repo, do not add practice files. Ask the user to start
    a session on the `practice-exercises` repo instead.
  - On the owner's PC: `practice/` here is read-only (Git hooks block commits and pushes).
    Commit and push in the separate `../practice-exercises` clone (branch `main`). A local
    hook then updates `practice/`, and commits and pushes `Bump practice submodule from
    <old id> to <new id> (N commits)` here, so don't do that by hand. If the link didn't change, read
    `.git/practice-hook.log` for the reason.
  - Folders in that repo sit at its root: `book questions/` and `string/`.
- If the user names a new topic, create the folder (e.g. `practice/book questions/lists/`) and start at `1-`.
- Note the space in `book questions` — quote paths in shell commands.
- Keep the user's code exactly as they wrote it unless they ask for fixes. If it has a bug, tell them and ask before changing it.

## When the user says "next"

"next" (or "next 5", "next 3"…) means: write the next batch of exercises from
the expansion reports. Default batch = 5. Do it end to end without asking
questions.

1. **Pick the batch:** run `python3 toolkit/next_exercises.py 5`. It lists the next
   missing exercises in report order, with file path, lesson, focus, task and
   commit message. Do only those. Never skip ahead or redo existing files. The
   helper scans `foundations/EXERCISE-EXPANSION-REPORT.md` first, then
   `intermediate/EXERCISE-EXPANSION-REPORT.md`, so "next" flows into the
   intermediate track once foundations is finished. Intermediate items are
   headed `Module NN` and commit as `Add Module NN exercise N`.
2. **Learn the style:** read that episode's `lesson-NN.md` and 2 existing files in
   its `exercises/` folder. Match their tone: short, beginner level, only concepts
   taught up to that lesson, a few `#` comments where they help.
3. **Write each file** following the report's rules:
   - runnable alone with `python3 <file>`, prints visible output;
   - no blocking `input()`: show it in a comment and simulate the value (Episode 07 pattern);
   - stdlib only; Episode 11 may use `pytest`, but each file is self-contained
     (code under test in the same file) and also runs as a script via a
     `if __name__ == "__main__":` block that calls the tests and prints a result;
   - create the `exercises/` folder if it doesn't exist (Episode 11).
4. **Cross-verify each file** before committing it:
   - run it and check the output really meets the report's "task" text;
   - Episode 11: also `python3 -m pytest <file> -q` (run `pip install pytest` first if missing);
   - reread the code as a reviewer: correct, matches focus, nothing beyond the lesson;
   - fix and rerun until it passes. If you cannot make it pass, stop the batch there,
     commit only the passing files, and explain what failed.
5. **Commit one file per commit** with the exact message from the script, e.g.
   `Add Episode 01 exercise 2` (episode zero-padded, exercise number not).
   `git add` only that one file — running exercises can create files (e.g. JSON in
   Episode 10); never commit those.
6. **Push once** after all commits in the batch: `python3 -m compileall -q foundations intermediate`, then push.
7. **Reply briefly:** a table of the files with ✅ and their output, then
   "N left — say next to continue."

## Before committing

1. Run the file: `python3 "<path>"` and show the output in your reply.
2. Run `python3 -m compileall -q foundations intermediate` (same check as CI).
3. Never commit `__pycache__/` or `.pyc` files.

## Commits

- One commit per exercise.
- Commit as the owner, not as Claude. Before the first commit in a session run:
  `git config user.name "Aniket-Datta"` and
  `git config user.email "91494389+Aniket-Datta@users.noreply.github.com"`.
  Use this GitHub noreply address, never a personal email: the account blocks
  pushes that expose a private email (GH007 "push declined due to email privacy").
- Do not sign commits (the cloud signing key isn't on the owner's GitHub account,
  so signed commits show "Unverified"). The owner re-signs them from their PC
  later. In the same setup step run:
  `git config commit.gpgsign false` and `git config tag.gpgsign false`.
  Check with `git log -1 --format=%G?` after the first commit: it must print `N`.
  If it doesn't, use `git -c commit.gpgsign=false commit ...` for every commit.
- No AI attribution anywhere: no `Co-Authored-By` lines, no "Generated with Claude"
  text, no session links, and don't mention Claude in commit messages.
- Message style (match history):
  - `Add book practice: <topic> <short name>` — e.g. `Add book practice: variables famous quote 2`
  - `Add Episode NN exercise N`
  - `Add Module NN exercise N` — intermediate track
- Push when done. Pushing to your `claude/...` branch is fine: the
  `auto-merge-claude` workflow checks it and merges it into `main` automatically.
  Do not open a pull request unless asked.
