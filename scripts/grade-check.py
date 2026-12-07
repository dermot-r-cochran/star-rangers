#!/usr/bin/env python3
"""LOCAL AUTHORING TOOL: re-checks the arithmetic of the sentience and sapience grades.

The grades are defined in story-bible/sentience-and-sapience-grades.md, and its
yardstick table grades Earth's kinds on our century's evidence; a second table
grades other worlds' kinds on the record's own evidence. Opus fills a row
and checks its citations; this script checks what can be computed from the row,
so each new row is checked the same way (the grade-a-kind skill, step 4).

What it checks, for every row of both tables:

1. The clear sapience columns named in the row are real columns, from the note's
   own list of eight, and none is named twice.
2. The count stated in the grade cell, "(N clear)", equals the number of clear
   columns named. A row with no clear column ("—") states none.
3. The grade follows from that count by the thresholds the note states (4, 2 and
   1 of 8): semi-, demisemi-, hemidemisemi-, or below the scale.
4. No column is counted clear and listed as partial in the same row.
5. A "columns a–b" range in the sentience cell lies within 1 to 8.

It also checks that the note still states the thresholds this script uses, so the
two cannot drift apart.

What it cannot check: whether a citation says what the row says it says, whether
evidence is clear or only partial, and anything about the record. Those are Opus's
judgement, done by reading the papers (the skill's steps 2 and 3).

Standard library only. Not part of npm test or CI: it checks a story-bible note,
not the build. Exit status 0 when every check passes, 1 when any fails.

    python scripts/grade-check.py                 # the note in the story bible
    python scripts/grade-check.py --file copy.md  # another copy, e.g. a planted error
"""

import argparse
import re
import sys
from pathlib import Path

NOTE = Path(__file__).resolve().parent.parent / "story-bible" / "sentience-and-sapience-grades.md"
# Every graded table, each under its own heading: our century's science, then the record's own.
TABLE_HEADINGS = ["## Earth's yardstick", "## Other worlds' kinds"]

# The note's eight sapience columns, in its own order and words.
SAPIENCE_COLUMNS = [
    "self-model", "other minds", "planning", "tool making",
    "culture", "open symbol", "abstraction", "accountability",
]

# Each added prefix halves the share: 1/2, 1/4, 1/8 of eight columns.
THRESHOLDS = [(4, "semi-"), (2, "demisemi-"), (1, "hemidemisemi-")]
BELOW = "below the scale"
THRESHOLD_SENTENCE = "the thresholds are 4, 2 and 1 of 8"


def strip_parentheses(text):
    """Remove parenthesised asides, nested ones included, leaving the column names."""
    out, depth = [], 0
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(depth - 1, 0)
        elif depth == 0:
            out.append(ch)
    return "".join(out)


def named_columns(cell):
    """The sapience columns a cell names, in order. Items not naming a column are ignored."""
    found = []
    for item in re.split(r"[,;]", strip_parentheses(cell)):
        item = item.strip().lower()
        for col in SAPIENCE_COLUMNS:
            if item == col or item.startswith(col + " "):
                found.append(col)
                break
    return found


def unnamed_items(cell):
    """Items in a clear cell that name no column: a typo or an invented column."""
    stripped = strip_parentheses(cell).strip()
    if stripped in ("—", "-", ""):
        return []
    bad = []
    for item in re.split(r"[,;]", stripped):
        item = item.strip()
        if item and not any(item.lower() == c or item.lower().startswith(c + " ")
                            for c in SAPIENCE_COLUMNS):
            bad.append(item)
    return bad


def expected_grade(count):
    for threshold, grade in THRESHOLDS:
        if count >= threshold:
            return grade
    return BELOW


def table_rows(text, heading):
    """The data rows of the first table under a heading, as lists of cells."""
    start = text.find(heading)
    if start < 0:
        return None
    rows, seen_table = [], False
    for line in text[start:].splitlines():
        if line.startswith("|"):
            seen_table = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells[0] in ("Kind",) or set(cells[0]) <= set("-: "):
                continue
            rows.append(cells)
        elif seen_table:
            break
    return rows


def check_row(cells):
    failures = []
    if len(cells) != 5:
        return [f"expected 5 cells, found {len(cells)}"]
    kind, clear, partial, grade, sentience = cells

    for item in unnamed_items(clear):
        failures.append(f"clear cell names no sapience column: {item!r}")

    clear_cols = named_columns(clear)
    dupes = {c for c in clear_cols if clear_cols.count(c) > 1}
    if dupes:
        failures.append(f"column named twice as clear: {', '.join(sorted(dupes))}")
    count = len(set(clear_cols))

    stated = re.search(r"\((\d+) clear\)", grade)
    if stated and int(stated.group(1)) != count:
        failures.append(f"grade cell says {stated.group(1)} clear; the clear cell names {count}")
    if not stated and count:
        failures.append(f"{count} clear column(s) named but the grade cell states no count")

    want = expected_grade(count)
    bold = re.search(r"\*\*(.+?)\*\*", grade)
    have = bold.group(1).strip() if bold else ""
    if have != want:
        failures.append(f"grade is {have!r}; {count} clear column(s) give {want!r}")

    overlap = set(clear_cols) & set(named_columns(partial))
    if overlap:
        failures.append(f"counted clear and listed partial: {', '.join(sorted(overlap))}")

    for a, b in re.findall(r"columns (\d+)[–-](\d+)", sentience):
        if not 1 <= int(a) <= int(b) <= 8:
            failures.append(f"sentience range columns {a}–{b} lies outside 1 to 8")

    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--file", type=Path, default=NOTE, help="the note to check")
    args = parser.parse_args()

    text = args.file.read_text(encoding="utf-8")
    problems = []
    if THRESHOLD_SENTENCE not in text:
        problems.append(f"note no longer says {THRESHOLD_SENTENCE!r}; update THRESHOLDS here to match it")

    rows = []
    for heading in TABLE_HEADINGS:
        found = table_rows(text, heading)
        if not found:
            problems.append(f"no table found under {heading!r}")
            continue
        rows.extend(found)

    for cells in rows:
        for f in check_row(cells):
            problems.append(f"{cells[0]}: {f}")

    if problems:
        for p in problems:
            print("FAIL", p)
        print(f"{len(problems)} failure(s) in {len(rows)} row(s)")
        return 1
    print(f"OK: {len(rows)} row(s) checked against the thresholds 4, 2 and 1 of 8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
