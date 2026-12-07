---
name: grade-a-kind
description: Grade an animal kind on Earth's yardstick in the story bible's sentience and sapience grades note (semi-, demisemi-, hemidemisemi-, below the scale), with every citation checked against its paper, or check or revise an existing row. Use when Dermot asks where a kind sits on the scale, asks for a kind to be added or a column checked, or rules on the grades. Also grades other worlds' kinds in the note's second table, on the record's own published evidence only. Not for meta-dimensional beings, persons, or anything in src/.
---

# Grading a kind on Earth's yardstick, or on the record's own evidence

Three pieces of work on 7 December 2026 followed one process: the corvid row (#2401), the rabbit and pigeon rows (#2403), and the pigeons' sentience column (#2404). Dermot's rule is that a process repeated three times becomes a candidate skill or artifact. He chose this skill with its check script, verbatim *"Skill plus the check script, as recommended"*, the same day.

The worked example is the note itself, `story-bible/sentience-and-sapience-grades.md`. His words that set the grades up, verbatim:

- *"definition of semi- demisemi- and hemidemisemi- sentience and sapience in very advanced animals"*
- *"compare with dolphins, whales, elephants, primates, dogs and cats"*
- *"semi-sapient animals also have secondary rights of protection but not protection from natural predators"*
- *"Includes demisemi and hemidemisemi"* (protection reaches every graded kind)
- *"Option 1, as recommended"* (a Smart Pet's collar is never evidence for its kind)
- *"Yes, add the candidacy line"* (candidacy is decided by fit, not grade)
- *"similar grades for advanced animals of other planets and ecosystems"* (the second table)
- *"super- or hyper- sentience or sapience is less easy to define or measure"* (nothing is graded above the line)

## Bounds: what a row may and may not assert

- **Story bible only.** A row is our century's science, and the Archive's voice names nobody from our century. Nothing reaches `src/`. An in-world page that needs a grade states it as the record's own survey, and that is separate work in the second tier.
- **Two tables, two kinds of evidence.** Earth's yardstick counts our century's papers. The other-worlds table (his request, 7 December 2026) counts only what published pages under `src/` state about a kind, and cites the page. Never fill an off-world column from Earth science, from a likeness to an Earth animal, or from invention: a kind's behaviour that no page states is world-building design, which is Fable's, and a canon assertion. Mark it *not on record*. The yardstick never stands in for a record kind.
- **Not graded at all:** persons and peoples; meta-dimensional beings, which have the Class I to III scheme (whether one can carry a grade is open and his); and anything above the sapience line, where no super- or hyper- is defined.
- **Clear evidence counts and partial does not** (settled by Fable, 7 December 2026, his to overrule). Partial results are listed beside the grade, never counted.
- **A Smart Pet's collar is never evidence for its kind** (his ruling). Only what the animal shows off its collar counts.
- **A grade counts columns, not height.** It sits below the sapience line only, and persons are never graded. It never reduces the Kernel's protection from harm. It decides protection, not Smart Pet candidacy. A low grade may mean under-measured, so say so where it does, as the whale and cat rows do.
- **Explain the epistemology, never invent the fact.** No citation enters the note unchecked. A column whose evidence has not been read is marked *not yet checked*, never guessed. That is how the pigeon sentience column stood until #2404.
- **No new column, threshold or grade name.** The eight columns and the 4, 2 and 1 of 8 thresholds are the definition. Changing them is a change to the definition, which is Opus's work at his direction, not a row.

## Who does what

- **Opus does all of it.** A row is a definition applied to our century's literature, and the note says a definition is Opus's work. Opus searches, reads, counts, writes and checks. Read-only web searches may go to a `web-fetch` subagent, but Opus decides what each result supports.
- **Fable** is not used, unless the work turns into designing a kind in the record, which is world-building design and Fable's (CLAUDE.md, *Which model does which work*). Then stop: that is outside this skill.
- **Dermot** is asked only where a choice is a genuine dilemma, put as lettered options with a recommendation. A wording or placement choice is settled on the recommendation and named in the PR.

## Steps

1. **Recall from memory, labelled as recall.** Draft the row in chat from what you know, and say plainly that the citations are unchecked. This is what #2401's first answer did. It is a draft, not a row.
2. **Check every citation against its paper or abstract**, or, for an off-world row, against the page it cites: quote the page and give the path. For each paper, confirm the authors, year and venue, and that the finding is what the row says. Expect corrections. On 7 December, the crow "funerals" turned out to be danger learning, not grief. The unfair-partner raven paper was in a different journal, with an author missing. The rabbit play and attachment evidence was weaker than recalled.
3. **Judge clear against partial, column by column.** A column is clear when the result replicates, holds outside the lab where that is possible, rules out a simpler explanation, and is shown across individuals, not in one star animal. Name the reason a column stays partial: a failed replication, authors who call the question open, a published challenge, or evidence from a related species only.
4. **Write the row and run the check.** Put the clear sapience columns first in the clear cell, each with its citation in parentheses. Then write the grade as `**<grade>** (N clear)`. Run `python scripts/grade-check.py`. It must pass. It checks the arithmetic and the column names, never the evidence.
5. **Add what the row teaches** to the bullets under the table, if anything: why a kind sits where it does, a family counted across species, or a finding that corrects a popular reading.
6. **Record**, in the same change:
   - a ruling from Dermot, verbatim, in the note and in the note's line in `story-bible/open-questions.md`, *Sentience and sapience grades*;
   - a ruling that touches protection, in `story-bible/intake-2026-12-07-defence-systems.md` and in the defence-systems bullet of `CLAUDE.md`;
   - a `changelog.d/YYYY-MM-DD-<slug>.md` fragment.
7. **Land it.** Open a PR whose body lists every citation with its verdict and says that nothing under `src/` changes. Watch it, and merge it when CI is green unless a genuine dilemma is open.

## The check script

`scripts/grade-check.py` is stdlib Python. It reads both tables (and fails if either heading is missing) and fails on:

- a clear column the note does not define;
- a column named twice;
- a stated count that differs from the columns named;
- a grade that the count does not give;
- a column both clear and partial;
- a sentience range outside 1 to 8;
- a note whose stated thresholds no longer match the script's.

`--file` checks a copy. Each check was shown to fail on a planted error when the script was written: a wrong grade, a wrong count, an overlap, a misspelt column, a range of 1–9, a changed threshold, and a duplicate. When the second table was added, a wrong grade, a renamed heading and an invented column in it each failed too. Re-run that test whenever the script changes. A check that cannot fail checks nothing.
