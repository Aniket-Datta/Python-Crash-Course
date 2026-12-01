# 🤝 Contributing Guide

Thanks for helping make this playlist better. You do not need to finish a whole track — one clear episode is plenty.

> [!TIP]
> Small changes are easier to review. Fix one lesson, add one script, or improve one explanation at a time.

---

## 🌱 Ways to help

| Idea | What it looks like |
| :--- | :--- |
| Add a lesson | Fill an empty episode folder with a short guide |
| Add a reference exercise | Put a working example in `exercises/ex01_name.py` |
| Fix a typo | Correct a command, output, or explanation |
| Improve portability | Make a command work on Windows, macOS, and Linux |
| Tighten docs | Clarify a step without adding extra noise |

---

## 🧭 Before you start

1. Fork the repository.
2. Make a branch with a short name, such as `episode-02` or `fix-lesson-01`.
3. Open the folder that matches your change.

---

## ✍️ Add an episode

Each episode folder should feel the same. Keep it simple:

```text
foundations/02-variables-and-types/
├── lesson-02.md
└── exercises/
    └── ex01_name.py
```

- `lesson-02.md` teaches the idea in plain language.
- `exercises/` holds small practice files, one per exercise.
- If a folder is still empty, keep its `.gitkeep` until real files arrive.

---

## 🧹 Style rules

- Write for someone reading for the first time. Short sentences win.
- Show commands for Windows, macOS, and Linux when they differ.
- Use forward slashes in paths so examples work everywhere.
- Keep code runnable. Test it before you share it.
- Use your own words. Do not paste text from other tutorials or references.

---

## ✅ Check before you commit

- [ ] The script runs and its output matches the lesson.
- [ ] Commands are correct for the platforms you mention.
- [ ] No generated folders or secret files are included.
- [ ] `git status` shows only the files you meant to change.

A clear commit message is enough: `Add Episode 02 lesson`, `Fix Python check command`, or `Clarify f-string example`.

---

## 📬 Open a pull request

Tell us what you changed, which folder it touches, and how you checked it. If you added a lesson, mention whether the reference script was tested.

---

## 📄 License note

By contributing, you agree that your work is shared under the repository's [MIT License](LICENSE). Keep your own attribution if you bring in outside material, and make sure you have permission to share it.
