"""List the next exercises still missing from the expansion report.

Usage:
    python3 toolkit/next_exercises.py        # next 5
    python3 toolkit/next_exercises.py 10     # next 10
    python3 toolkit/next_exercises.py all    # everything left

An exercise counts as done when its file exists in the episode's exercises/ folder.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "foundations" / "EXERCISE-EXPANSION-REPORT.md"

EPISODE_HEADER = re.compile(r"^## Episode (\d{2}) - ")
TABLE_ROW = re.compile(r"^\|\s*(\d{2})\s*\|\s*(ex\d{2}_\w+\.py)\s*\|([^|]*)\|([^|]*)\|")


def find_episode_dir(episode):
    matches = sorted((ROOT / "foundations").glob(f"{episode}-*"))
    return matches[0] if matches else None


def pending_exercises():
    episode = None
    for line in REPORT.read_text(encoding="utf-8").splitlines():
        header = EPISODE_HEADER.match(line)
        if header:
            episode = header.group(1)
            continue
        row = TABLE_ROW.match(line)
        if not (episode and row):
            continue
        number, filename, focus, task = (part.strip() for part in row.groups())
        episode_dir = find_episode_dir(episode)
        if episode_dir is None:
            continue
        path = episode_dir / "exercises" / filename
        if not path.exists():
            yield {
                "episode": episode,
                "number": int(number),
                "path": path.relative_to(ROOT).as_posix(),
                "lesson": next(episode_dir.glob("lesson-*.md"), None),
                "focus": focus,
                "task": task,
            }


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "5"
    items = list(pending_exercises())
    total = len(items)
    if arg != "all":
        items = items[: int(arg)]

    if not items:
        print("All exercises in the report are done.")
        return

    print(f"{total} exercise(s) left. Next {len(items)}:\n")
    for item in items:
        lesson = item["lesson"].relative_to(ROOT).as_posix() if item["lesson"] else "-"
        print(f"Episode {item['episode']} exercise {item['number']}")
        print(f"  file:    {item['path']}")
        print(f"  lesson:  {lesson}")
        print(f"  focus:   {item['focus']}")
        print(f"  task:    {item['task']}")
        print(f"  commit:  Add Episode {item['episode']} exercise {item['number']}\n")


if __name__ == "__main__":
    main()
