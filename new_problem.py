#!/usr/bin/env python3
"""
Scaffold a new LeetCode problem and update the README progress table.

Usage:
    python new_problem.py <number> "<title>" <difficulty> [topic] [--url URL] [--date YYYY-MM-DD]

Examples:
    python new_problem.py 1 "Two Sum" easy arrays --url https://leetcode.com/problems/two-sum/
    python new_problem.py 20 "Valid Parentheses" easy stack

What it does:
    1. Creates solutions/<NNNN>-<slug>/solution.py (from template) and notes.md
    2. Appends a row to the README progress table
    3. Recomputes the solved counts in the stats line
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
TEMPLATE = ROOT / "solutions" / "template.py"

TABLE_END = "<!-- PROGRESS_TABLE_END -->"
STATS_START = "<!-- STATS_START -->"
STATS_END = "<!-- STATS_END -->"

DIFFICULTIES = {"easy", "medium", "hard"}


def slugify(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s or "problem"


def build_row(number, title, difficulty, topic, date, rel_path, url):
    name_cell = f"[{title}]({url})" if url else title
    sol_cell = f"[solution]({rel_path})"
    diff = difficulty.capitalize()
    return f"| {number} | {name_cell} | {diff} | {topic or '-'} | {date} | {sol_cell} |"


def recompute_stats(text: str) -> str:
    # Count difficulty cells inside the table body.
    body = text.split("<!-- PROGRESS_TABLE_START -->", 1)[1].split(TABLE_END, 1)[0]
    rows = [r for r in body.splitlines() if r.strip().startswith("|") and "---" not in r]
    # Skip the header row (contains "Problem").
    data_rows = [r for r in rows if "| Problem |" not in r]
    counts = {"Easy": 0, "Medium": 0, "Hard": 0}
    for r in data_rows:
        for d in counts:
            if f"| {d} |" in r:
                counts[d] += 1
    total = sum(counts.values())
    stats = (f"**Solved: {total}** · Easy: {counts['Easy']} · "
             f"Medium: {counts['Medium']} · Hard: {counts['Hard']}")
    return re.sub(
        re.escape(STATS_START) + r".*?" + re.escape(STATS_END),
        f"{STATS_START}\n{stats}\n{STATS_END}",
        text,
        flags=re.DOTALL,
    )


def main():
    p = argparse.ArgumentParser(description="Scaffold a LeetCode problem.")
    p.add_argument("number", type=int, help="Problem number, e.g. 1")
    p.add_argument("title", help='Problem title, e.g. "Two Sum"')
    p.add_argument("difficulty", help="easy | medium | hard")
    p.add_argument("topic", nargs="?", default="", help="e.g. arrays, dp, graphs")
    p.add_argument("--url", default="", help="LeetCode problem URL")
    p.add_argument("--date", default=dt.date.today().isoformat(),
                   help="Date solved (default: today)")
    args = p.parse_args()

    difficulty = args.difficulty.lower()
    if difficulty not in DIFFICULTIES:
        sys.exit(f"difficulty must be one of {sorted(DIFFICULTIES)}, got '{args.difficulty}'")

    slug = slugify(args.title)
    folder_name = f"{args.number:04d}-{slug}"
    folder = ROOT / "solutions" / folder_name
    if folder.exists():
        sys.exit(f"Folder already exists: {folder.relative_to(ROOT)}")
    folder.mkdir(parents=True)

    # solution.py from template
    tmpl = TEMPLATE.read_text()
    solution = tmpl.format(number=args.number, title=args.title,
                           difficulty=difficulty.capitalize(),
                           topic=args.topic or "-", url=args.url or "(no link)")
    (folder / "solution.py").write_text(solution)

    # notes.md
    (folder / "notes.md").write_text(
        f"# {args.number}. {args.title}\n\n"
        f"- Difficulty: {difficulty.capitalize()}\n"
        f"- Topic: {args.topic or '-'}\n"
        f"- Link: {args.url or '(no link)'}\n\n"
        "## Approach\n\n\n## Complexity\n- Time:\n- Space:\n\n## Gotchas\n\n"
    )

    # Update README
    text = README.read_text()
    rel_path = f"solutions/{folder_name}/solution.py"
    row = build_row(args.number, args.title, difficulty, args.topic,
                    args.date, rel_path, args.url)
    if TABLE_END not in text:
        sys.exit("Could not find the progress-table marker in README.md")
    text = text.replace(TABLE_END, f"{row}\n{TABLE_END}", 1)
    text = recompute_stats(text)
    README.write_text(text)

    print(f"Created {folder.relative_to(ROOT)}/solution.py")
    print(f"Added row to progress table. Now go solve it, then:")
    print(f'  git add . && git commit -m "Solve #{args.number} {args.title}" && git push')


if __name__ == "__main__":
    main()
