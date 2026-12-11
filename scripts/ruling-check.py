#!/usr/bin/env python3
"""LOCAL AUTHORING TOOL: checks the structure of a recorded ruling.

A ruling of Dermot's is recorded in a story-bible intake file, indexed in
story-bible/open-questions.md when anything in it is open, and logged in a
changelog.d/ fragment (the record-a-ruling skill). Opus writes all three and checks
the ruling against canon; this script checks what can be checked mechanically, so
every ruling is recorded the same way (the skill's step 6).

What it checks, for each intake file given:

1. Every origin label is one of the words CLAUDE.md defines (his, accepted,
   extension), or "recommendation", which marks a question put to him and not
   yet ruled.
2. The intake carries at least one origin label.
3. An intake that labels anything "origin: his" quotes his words: a "> "
   blockquote line or an italic quotation, *"...".
4. An intake that labels anything "origin: accepted" quotes his acceptance the same
   way and names what else he was offered: a lettered option such as "(b)", an
   "Option", or the words "offered", "not taken", "beside" or "alternatives" (which
   covers "no alternatives were put to him").
   Checks 3 and 4 read the whole intake, because the house form quotes his words
   once, near the top, and labels the decisions that follow from them below.
5. A section whose heading begins "Ruled" or "Settled" holds no
   "origin: recommendation": once ruled, a question is no longer a recommendation.
6. If a heading says a question is open for him ("open for him", "Open, his",
   "open choices") and the section holds no "RULED" line since, the intake's file
   name appears in story-bible/open-questions.md.
7. The changelog names the intake: a changelog.d/ fragment, CHANGELOG.md or the
   changelog/ archive mentions its path, and a fragment that does so carries an
   origin label.

What it cannot check: whether a quotation is what he actually said, whether a
reading follows from the rule it names, and whether anything contradicts canon.
Those are Opus's judgement (the skill's steps 2 to 4).

Standard library only. Not part of npm test or CI: it checks story-bible notes,
not the build, and intakes written before 8 December 2026 need not carry labels.
Exit status 0 when every check passes, 1 when any fails.

    python scripts/ruling-check.py story-bible/intake-2026-12-11-x.md
    python scripts/ruling-check.py --changed     # intakes changed against origin/main
    python scripts/ruling-check.py --root DIR f.md   # check a copy, e.g. a planted error
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ALLOWED = {"his", "accepted", "extension", "recommendation"}
LABEL = re.compile(r"origin:\s*([A-Za-z-]+)")
ITALIC_QUOTE = re.compile(r'\*"[^"]+"\*|\*“[^”]+”\*')
ALTERNATIVES = re.compile(
    r"\([b-d]\)|\boption\b|\boffered\b|\bnot taken\b|\bbeside\b|\balternatives?\b", re.I
)
OPEN_FOR_HIM = re.compile(r"open for him|^Open, his|open choices", re.I)


def sections(text):
    """Split a note into (heading, body) pairs at "## " headings."""
    parts = []
    heading, body = "", []
    for line in text.splitlines():
        if line.startswith("## "):
            parts.append((heading, "\n".join(body)))
            heading, body = line[3:].strip(), []
        else:
            body.append(line)
    parts.append((heading, "\n".join(body)))
    return parts


def has_his_quote(body):
    return any(l.lstrip().startswith("> ") for l in body.splitlines()) or bool(
        ITALIC_QUOTE.search(body)
    )


def check_intake(path, root):
    errors = []
    text = path.read_text(encoding="utf-8")
    name = path.name
    labels = LABEL.findall(text)
    if not labels:
        errors.append(f"{name}: no origin label anywhere")
    for word in labels:
        if word not in ALLOWED:
            errors.append(f"{name}: unknown origin label 'origin: {word}'")
    open_section = False
    for heading, body in sections(text):
        whole = heading + "\n" + body
        where = heading or "(before the first heading)"
        words = set(LABEL.findall(whole))
        if re.match(r"(Ruled|Settled)", heading) and "recommendation" in words:
            errors.append(f"{name}: section '{where}' is ruled but still says origin: recommendation")
        if OPEN_FOR_HIM.search(heading) and "RULED" not in body:
            open_section = True
    if "his" in labels and not has_his_quote(text):
        errors.append(f"{name}: labels origin: his but quotes nothing of his")
    if "accepted" in labels:
        if not has_his_quote(text):
            errors.append(f"{name}: labels origin: accepted but quotes no acceptance")
        if not ALTERNATIVES.search(text):
            errors.append(f"{name}: labels origin: accepted but names no alternative offered")
    if open_section:
        index = root / "story-bible" / "open-questions.md"
        if not index.exists() or name not in index.read_text(encoding="utf-8"):
            errors.append(f"{name}: has an open section but is not named in story-bible/open-questions.md")
    rel = f"story-bible/{name}"
    fragments = [f for f in sorted((root / "changelog.d").glob("*.md")) if f.name != "README.md"]
    named = [f for f in fragments if rel in f.read_text(encoding="utf-8")]
    for f in named:
        if not LABEL.search(f.read_text(encoding="utf-8")):
            errors.append(f"{name}: changelog.d/{f.name} names it but carries no origin label")
    released = [root / "CHANGELOG.md"] + sorted((root / "changelog").glob("*.md"))
    if not named and not any(f.exists() and rel in f.read_text(encoding="utf-8") for f in released):
        errors.append(f"{name}: no changelog entry names {rel}")
    return errors


def changed_intakes(root):
    out = subprocess.run(
        ["git", "diff", "--name-only", "origin/main", "--", "story-bible/"],
        cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    return [root / p for p in out.split() if Path(p).name.startswith("intake-") and (root / p).exists()]


def main():
    here = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="*", help="intake files to check")
    ap.add_argument("--changed", action="store_true", help="check intakes changed against origin/main")
    ap.add_argument("--root", default=str(here), help="repository root (for a planted-error copy)")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    files = [Path(f) if Path(f).is_absolute() else root / f for f in args.files]
    if args.changed:
        files += changed_intakes(root)
    if not files:
        print("ruling-check: no intake given (name one, or use --changed)")
        return 1
    errors = []
    for f in files:
        errors += check_intake(f, root)
    for e in errors:
        print("FAIL", e)
    print(f"ruling-check: {len(files)} intake(s), {len(errors)} failure(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
