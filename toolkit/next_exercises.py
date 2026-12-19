"""List the next exercises still missing from the expansion reports.

Usage:
    python3 toolkit/next_exercises.py        # next 5
    python3 toolkit/next_exercises.py 10     # next 10
    python3 toolkit/next_exercises.py all    # everything left

Scans the foundations report first, then the intermediate report, so "next"
flows from one track into the next once a track is complete.

An exercise counts as done when its file exists in the module's exercises/ folder.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Each track: the report header word, its report file, and the folder that
# holds its numbered module directories. Scanned in this order.
TRACKS = [
    ("Episode", ROOT / "foundations" / "EXERCISE-EXPANSION-REPORT.md", ROOT / "foundations"),
    ("Module", ROOT / "intermediate" / "EXERCISE-EXPANSION-REPORT.md", ROOT / "intermediate"),
]

TABLE_ROW = re.compile(r"^\|\s*(\d{2})\s*\|\s*(ex\d{2}_\w+\.py)\s*\|([^|]*)\|([^|]*)\|")


def pending_for_track(label, report, root):
    if not report.exists():
        return
    header_re = re.compile(rf"^## {label} (\d{{2}}) - ")
    episode = None
    for line in report.read_text(encoding="utf-8").splitlines():
        header = header_re.match(line)
        if header:
            episode = header.group(1)
            continue
        row = TABLE_ROW.match(line)
        if not (episode and row):
            continue
        number, filename, focus, task = (part.strip() for part in row.groups())
        matches = sorted(root.glob(f"{episode}-*"))
        episode_dir = matches[0] if matches else None
        if episode_dir is None:
            continue
        path = episode_dir / "exercises" / filename
        if not path.exists():
            lesson = next(episode_dir.glob("lesson-*.md"), None)
            yield {
                "label": label,
                "episode": episode,
                "number": int(number),
                "path": path.relative_to(ROOT).as_posix(),
                "lesson": lesson.relative_to(ROOT).as_posix() if lesson else "-",
                "focus": focus,
                "task": task,
            }


def pending_exercises():
    for track in TRACKS:
        yield from pending_for_track(*track)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "5"
    items = list(pending_exercises())
    total = len(items)
    if arg != "all":
        items = items[: int(arg)]

    if not items:
        print("All exercises in the reports are done.")
        return

    print(f"{total} exercise(s) left. Next {len(items)}:\n")
    for item in items:
        print(f"{item['label']} {item['episode']} exercise {item['number']}")
        print(f"  file:    {item['path']}")
        print(f"  lesson:  {item['lesson']}")
        print(f"  focus:   {item['focus']}")
        print(f"  task:    {item['task']}")
        print(f"  commit:  Add {item['label']} {item['episode']} exercise {item['number']}\n")


if __name__ == "__main__":
    main()
