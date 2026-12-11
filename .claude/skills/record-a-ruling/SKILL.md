---
name: record-a-ruling
description: Record one of Dermot's rulings or directions about the world in the story bible. The skill puts his words verbatim in an intake, checks the ruling against canon, labels each decision's origin, settles what precedent already answers, puts genuine dilemmas to him as lettered choices, indexes what stays open, logs it in a changelog fragment, and lands it through a PR. Use when he states a new direction, an addendum to one, or a choice among options already put to him (*"Agreed"*, *"Option A"*). Not for drafting prose, designing a people, world or language (Fable's), or editing anything under src/, which is separate second-tier work.
---

# Recording a ruling in the story bible

Five rulings on 11 December 2026 were recorded the same way, all about *The Fifth Millennium* (the second cycle, from about 4275 UCSD):

1. longevity and repair, with his *"Agreed"* to the open question (#2670);
2. longer sublight journeys (#2671);
3. the two treatments that each halve the rate of ageing (#2675);
4. disabilities that are differences rather than defects (#2677);
5. star systems that neither fold transit nor the harmonic corridors reach (#2679).

His rule, verbatim (5 December 2026): *"As a general rule any process that we have already repeated three or more times should be considered as a possible skill or artifact"*. Offered a skill, an artifact, both or neither, he chose *"(a)"*, the skill. Asked whether the meta-skill for designing skills should be built too, he chose *"Recording skill only (Recommended)"*. So this skill was built by hand to the house standard, as the first three were. The meta-skill is offered again when a fifth skill is wanted.

The rule it serves most is his of 8 December 2026, verbatim: *"The copyright angle does not prevent you from adding new ideas or extensions within the existing framework, however it does raise the question of true origin in terms of how those ideas are derived and generated"*, then *"Yes, add it"*. The record is the evidence of which ideas are his, so every decision carries its source.

The worked example is `story-bible/intake-2026-12-11-fifth-millennium-longevity.md`: one ruling and four addenda in one intake.

## Bounds: what a recording may and may not assert

- **Story bible only.** A ruling is recorded in `story-bible/`, in `CLAUDE.md` where it is a standing rule or a cycle-level fact, and in a `changelog.d/` fragment. Nothing under `src/` changes here. A page that needs the ruling is a second-tier draft of its own, made when a chapter needs it (the 20 September revelation ruling).
- **His words, then what follows from them, then nothing more.** The intake quotes him verbatim, typos included where they carry no meaning. The readings that follow from his words are labelled as readings. Anything the record has not settled is marked open, never filled in.
- **Every decision carries one origin label** (CLAUDE.md, *Every recorded decision says where the idea came from*):
  - `origin: his` for his idea, with his words quoted;
  - `origin: accepted` for a proposal he accepted, with his acceptance quoted and the alternatives he was offered named;
  - `origin: extension` for a reading inside a rule he set, with the rule named.
  
  `origin: recommendation` marks a question put to him and not yet answered. Once he answers, it becomes `accepted`. A decision with mixed sources is labelled part by part.
- **A clash is a dilemma, not a fix.** Where the ruling meets published canon, say which canon it meets, and whether it extends, clarifies or conflicts. Resolve nothing silently. An earlier approval is no shield, and a locked page is never changed (CLAUDE.md, *Existing canon changes only by...*).
- **Correct your own earlier wording when his numbers overrule it, and say so.** On 11 December, *"keeps that look"* was Opus's wording, and his halving of the ageing rate made it untrue past 50. The intake now says what replaced it and why.
- **No design.** What a people's body, a world, a language or a vessel is stays Fable's. A ruling that asks for one is recorded with the design listed as open, and the design is queued separately.

## Who does what

- **Opus records and checks.** It quotes him, reads the canon the ruling meets, writes the intake, labels each decision, settles what a precedent or standing rule already answers (named in the intake and the PR body), and computes any figures. On 11 December those were years lived against biological age under two halvings, and distance at a fraction of light speed over a lifetime.
- **Fable** is used only if the ruling calls for world-building design or an approval Opus cannot settle by precedent, batched into one request (CLAUDE.md, *Who approves whom*).
- **Dermot** is asked only about a genuine dilemma or conflict, as lettered choices with the recommendation marked. Anything else is settled on the recommendation, which the PR names so he can overrule it.

## Steps

1. **Start clean.** Fetch `origin/main` and restart the working branch from it. Read the intake the ruling extends, if there is one, and the line in `story-bible/open-questions.md`.
2. **Quote him.** Put his words verbatim in the intake under `origin: his`. A new direction gets a new `story-bible/intake-YYYY-MM-DD-<slug>.md`. An addendum to a ruling already recorded goes in the same intake as a dated addendum, so one subject stays in one place.
3. **Measure it against the record.** Search `src/` and `story-bible/` for every page the ruling touches, and quote the lines it meets, with their paths. Say what it extends, clarifies or conflicts with. Check the computed parts and show the arithmetic.
4. **Settle, label and ask.** Label each decision. Settle by precedent what a standing rule already answers, as `origin: extension` with the rule named. Put each genuine dilemma to him as lettered choices with a recommendation, labelled `origin: recommendation`. When he answers, record his words and relabel the decision `origin: accepted`, naming what he was offered.
5. **Index what stays open.** Add or update the intake's section in `story-bible/open-questions.md`, with each open item and, once ruled, the ruling. Where the ruling is cycle-level or a standing rule, update the sentence in `CLAUDE.md` that carries it, keeping his words.
6. **Log it and check it.** Write a `changelog.d/YYYY-MM-DD-<slug>.md` fragment that names the intake and carries the origin labels. Run `python scripts/ruling-check.py <intake>` (or `--changed`), then `npm ci` if needed and `npm test`. Both must pass.
7. **Land it.** Open a PR. Its body says that nothing under `src/` changes, lists what was settled by precedent and why, and names any choice that is open. Merge when CI is green, unless a choice put to him is still open. Then the PR waits, and its body names the choice.

## The check script

`scripts/ruling-check.py` is stdlib Python, marked LOCAL AUTHORING TOOL, and never a gate. It checks structure, not truth. For each intake given, it fails on:

1. an origin label outside *his*, *accepted*, *extension* and *recommendation*;
2. an intake with no origin label at all;
3. an intake labelled `origin: his` that quotes nothing of his (a `> ` line or an italic *"..."*);
4. an intake labelled `origin: accepted` that quotes no acceptance or names no alternative offered (a lettered option, *Option*, *offered*, *not taken*, *beside* or *alternatives*, which covers *no alternatives were put to him*);
5. `origin: recommendation` left in a section headed *Ruled* or *Settled*;
6. a section headed as open for him, and not ruled since, whose intake is missing from `story-bible/open-questions.md`;
7. no changelog entry naming the intake, or a `changelog.d/` fragment that names it but carries no label.

Checks 3 and 4 read the whole intake, because the house form quotes his words once, near the top, and labels the decisions below. `--root` checks a copy of the tree.

When the script was written, each check was shown to fail on a planted error in a copy of the worked example: an unknown label, every label removed, every quotation removed, every named alternative removed, a recommendation under a *Ruled* heading, an unindexed *Open for him* section, the fragments and changelog mention removed, and the fragment's labels removed. Re-run those plants whenever the script changes. A check that cannot fail checks nothing.

Run over the December intakes on 11 December 2026, it found seven intakes dated from 8 December with no origin label. Five were season-17 episode intakes, and the other two were `archive-voice` and `migration-guide-move`. One unlabelled changelog fragment was also found and was labelled. The seven are left for a labelling pass of their own, because the label goes only where an intake's wording already shows the source.
