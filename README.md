# LeetCode / Algorithms Practice

Daily algorithms practice in Python. One problem a day keeps the streak alive.

## How I work

1. Pick a problem on LeetCode.
2. Scaffold it: `python3 new_problem.py 1 "Two Sum" easy arrays --url https://leetcode.com/problems/two-sum/`
3. Solve it in the generated `solution.py`, jot notes in `notes.md`.
4. Commit and push:
   ```bash
   git add .
   git commit -m "Solve #1 Two Sum"
   git push
   ```

The scaffolding step also auto-adds a row to the progress table below.

## Progress

<!-- STATS_START -->
**Solved: 0** · Easy: 0 · Medium: 0 · Hard: 0
<!-- STATS_END -->

<!-- PROGRESS_TABLE_START -->
| # | Problem | Difficulty | Topic | Date | Solution |
|--:|---------|:----------:|-------|------|----------|
<!-- PROGRESS_TABLE_END -->

## Repo layout

```
leetcode-practice/
├── README.md          # this file + progress table
├── new_problem.py     # scaffolds a problem and updates the table
├── solutions/
│   ├── template.py    # starting point copied for each problem
│   └── 0001-two-sum/  # one folder per problem
│       ├── solution.py
│       └── notes.md
```
