---
name: regime-design
description: Design, extend or check a mathematical regime of the Fian Ilchruinne cosmology (the axioms a Metawright settles, in the story bible's regime-design notes), or answer one of Dermot's questions about one. Use when he asks for a new regime, a change to a regime's logic, number, set or infinity, numbers or geometry inside a regime, or groupings of regimes or Metawrights. Not for physics, which is the archecluster's, nor for anything in src/.
---

# Designing a mathematical regime

Four pieces of work on 4 and 5 December 2026 followed one process: the second regime, the third regime, the third regime's numbers that are not ratios, and the groupings note. This skill writes the process down, because Dermot's rule is that a process repeated three times becomes a skill or artifact. The worked examples are the files themselves:

- `story-bible/regime-design.md`: the second regime, and **Conseleme's floor** for every regime.
- `story-bible/regime-design-third.md`: the third regime, the most complete example.
- `story-bible/regime-groupings.md`: a note that weighs a question rather than designing a regime.
- `story-bible/intake-2026-12-04-another-regime.md`, `intake-2026-12-05-third-regime.md` and `intake-2026-12-05-non-ratio-and-groupings.md`: the intakes.

## Bounds: what a regime design may assert

- **Story bible only.** Nothing reaches `src/`. The first cycle's record names no other regime and has never met one. A regime is structure for a future metacycle (CLAUDE.md, *A different Metawright*).
- **Nothing crosses** between regimes, or between a regime and the first cycle's record.
- **The floor binds every regime.** Non-contradiction, singleness, soundness, permanence, and a shared core of connectives. Bivalence is not on the floor; it is our own Metawright's axiom. Every design file has an *Against Conseleme's floor* section that takes the five points in turn.
- **Truth is absolute** holds in every regime. A truth-value gap is an absence of value and never *it depends*, the middle rung, or the unknown. A number such as ⊥ is a number and never a truth value.
- **Gaps, never gluts** (his *"allow multivalued partial logic"*, 4 December 2026).
- **Explain the epistemology, never invent the fact**, including negative facts. Whether Metawrights have kinship, how many there are, which Metawright settles a regime, and native names are left unruled until a cycle needs them. Mark these absent; don't assert them either way (the groupings note, choice 2).
- **The physics is not the regime's.** The parallel postulate, superposition and the like belong to the archecluster. A regime may note a consequence of its mathematics for any physics there, labelled as a consequence and not a design.

## Who does what

- **Fable designs** (world-building design, CLAUDE.md *Which model does which work*). Brief it with Dermot's words verbatim, the floor, the bounds above, and the file to write. Ask it to mark anything recalled and not re-read (an attribution, a paper) as unverified, and to separate what it computed from what it reasoned by hand.
- **Opus checks the computed parts** independently, then triages the choices. Fable has over-claimed a check before. On 5 December it reported R's transitivity checked "on all quadruples" when it had sampled 26 points. Re-run every count and claim; don't trust the summary.
- **Dermot** sees only a genuine dilemma. Everything else is settled on the recommendation, recorded as his to overrule, and later recorded as confirmed if he confirms it.

## Steps

1. **Intake.** Create `story-bible/intake-YYYY-MM-DD-<slug>.md` with his messages verbatim, including mid-task ones, and what each asked for.
2. **Design** (Fable, in a worktree or on the branch). Either a new `regime-design-<name>.md` or a new section in an existing one, laid out as in `regime-design-third.md`:
   - a **Status** line (designed by, checked by, and whether the choices are confirmed);
   - a **Scope** line ("Nothing here reaches `src/`");
   - the logic, then number, then order, then set and infinity, as each applies;
   - *Against Conseleme's floor*, point by point;
   - *What a cycle set there would show (structure only)*;
   - *How it was checked*, with Opus's check as its own paragraph;
   - the choices, *Settled by Fable*, and *Left open*.
3. **Check** (Opus).
   - Run `python scripts/regime-check.py`. Every section must pass.
   - Where the design adds or changes a computed claim, first add it to the script as a check, then confirm the check fails on a planted error (copy the script, break one rule with `sed`, run the copy). A check that cannot fail checks nothing. The k3 section first defined "or" through "and", so its De Morgan check passed against a broken table.
   - Record in the design file what was sampled and how far, e.g. "all 331,776 quadruples of the 24 points other than ⊥". A finite check is not a proof; say so.
   - Check every quotation of published lore against its file.
4. **Triage the choices.** Settle by precedent wherever one applies, and say which precedent. Put only a genuine dilemma to him, as lettered options with a recommendation.
5. **Record**, in the same change:
   - the metacycle paragraph, which must stay word-for-word identical in `CLAUDE.md` and `story-bible/story-bible-summary.md`;
   - `story-bible/open-questions.md`, *Kept unseen on purpose*;
   - `story-bible/README.md`, the design-notes line, for a new file;
   - `story-bible/cascade-structure-and-limits.md`, item 4, if the regime ladder changes;
   - a `changelog.d/YYYY-MM-DD-<slug>.md` fragment.
6. **Land it.** Run `npm test`, then open a PR whose body names what it commits the story bible to and any choice settled on the recommendation. Merge when green unless a genuine dilemma is open.
7. **Confirmation.** When he confirms, update the Status line, the *Choices* heading, the intake, and the metacycle paragraph in both files. Add a changelog fragment.

## Adding a regime to the check script

`scripts/regime-check.py` is stdlib Python with one section per structure (`--list` shows them). A new regime gets a `check_<name>()` that returns a list of failure strings and an entry in `SECTIONS`. Check the regime's claims against the rules **as the design file states them**, not against each other. Check the computable floor points (non-contradiction, and agreement with our connectives on valued statements) for any new logic.
