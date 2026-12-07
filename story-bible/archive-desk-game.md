# The Archive desk: a design note for a reading game

**Status: RULED 7 December 2026, all three as recommended** (Dermot, verbatim: *"All as recommended"*): (1)(a) build a three-case deck now, (2)(a) out of world, outside the Codex, (3)(a) no score. **Built 7 December 2026** as `src/archive-desk/index.md`, cases 1, 3 and 4 of the table below. It departs from this note in three ways. It has no script at all, so it keeps no client-local note either. "Too high" and "too low" are named once, for the whole page, not per case. And it shows only on an edition whose `collections.codex` carries all six Codex entries it links to; elsewhere it says so in one line, and the Codex index sentence that links it is gated the same way. Its claims are worded from Sen's own words: *rightly attributed to Sen's desk* and *rightly filed under the title*. Written the same day (Opus), from his question *"what kind of interactive game, if any, would complement the Star Rangers story?"* and his *"Yes, write it up"* to the answer. The decisions are at the end.

## In short

A small game in which the reader grades claims instead of solving mysteries. Each case is one claim already in the record, with links to the pages that bear on it. The reader picks the genus they think it holds (verified, consistent, sole or carried), and then sees how the Survey Archive graded it and why. It is a reader's page on the existing static site, outside the Codex collection, built only from text the record already holds. It is not a separate repository or service, and it does not add a game layer on top of the story.

## Why this game, and not another

- **It plays the core theme.** Truth stays absolute and trust is built from partial evidence, never finished (`CLAUDE.md`, the core-theme clause). In the game, the claim is either sound or it isn't. What the reader builds is a grade, and the grade says how far the claim can be trusted, not whether it is true.
- **The record already has the mechanic.** Sen's *Standing Claims* (`src/codex/standing-claims.md`) sets out four genera of holding, each with the test it has actually passed. Its companion, *Marked Absences* (`src/codex/marked-absences.md`), gives five words for gaps: sealed, unsettled, live, provisional, unverifiable. Strozzi's question to every junior linguist (*what would have to be true for this to be wrong, and did you look*) is the prompt. Nothing has to be invented to make it playable.
- **It keeps mysteries shadow-shaped.** A case is a grading, never a solution. Where the record leaves something open, the right answer is *sole* or *carried*. The game can't reveal what the story hasn't, because it has no answers of its own.
- **It suits the register he loves.** The work is attention: reading sources side by side and noticing what a claim has and hasn't beaten. That is the register of *The Dark-Down* and *The Character of the Light*, not plot mechanics.
- **It sits inside the settled rules.** The site stays static with no accounts (`CLAUDE.md`, 2026-08-04). When Evennia was rejected on 25 August 2026, the record placed further interactivity in "the static model's headroom" (`open-questions.md`). The reading-mode switcher, `src/js/presentation.js`, is the worked example to copy.

## How a case plays

1. **The claim.** One line, as the record states it, for example: *the Day 47 closure of the Dock Seven chronometer discrepancy, as a calibration issue, was unsound.*
2. **The sources.** Links to the pages that bear on it, opened in place or in a new tab. The game quotes nothing that is not on those pages.
3. **The question.** Strozzi's, word for word. Then the four genera, each with Sen's one-line definition.
4. **The reader's grade.** One choice. Nothing is timed, and there are no lives, streaks or badges.
5. **The desk's grading.** The genus the record gives the claim, with a link to the passage of *Standing Claims* that grades it. The reader's choice is shown beside the desk's grading and is not marked right or wrong. Sen's own line applies: *"none of them is a reproach."* Grading too high and grading too low are named as different things, because the paper treats them differently. Filing a claim above what it has survived is the error. Holding a consistent reading is not.

Without script, every case still reads as a plain page, with the desk's grading behind a `<details>` element. With script, the only state is an optional client-local note of which cases the reader has opened, in one localStorage key, and it degrades to nothing.

## The first cases already exist

*Standing Claims* grades four claims, one per genus. They are the opening deck as they stand:

| Case | The claim | The desk's genus | Sources already on the site |
|---|---|---|---|
| 1 | The Day 47 closure (a calibration issue) was unsound | verified | `codex/incident-report-001`, `codex/maintenance-log-day-49-dock-seven` |
| 2 | The Tideward Sisterhood's obligation is a *tribute* | consistent, later superseded | `characters/ilsabet-marrowtide` |
| 3 | The fragment is titled *Paper Galaxies* | sole | `codex/paper-galaxies-audit-dialogue` |
| 4 | The voice in the Hall of Quiet Instruments is this desk's | carried | `codex/hall-of-quiet-instruments-dialogue` |

**A known limit: case 2 is thin.** Cases 1, 3 and 4 can be graded from their own sources. The incident report records the closure, and its note records the Day 49 return. The audit dialogue gives the title from Sen alone. The Hall dialogue states its provisional voiceprint and the missing roster entry. Case 2 can't be graded that way. Marrowtide's page doesn't carry the *tribute* rendering or its correction, and the superseded translation is not a page of its own, so today the only source is *Standing Claims*, which is the answer key. Case 2 waits until the record files the translation pair, or the deck opens with three cases.

*Marked Absences* would make a second deck with the same mechanic, grading gaps instead of holdings. Its sources would need the same check first.

**Canon status, stated on the page.** The answer key is a Codex entry, which makes it canon-for-its-author, not lore. So the page says *the desk's grading*, never *the answer*. That is the theme working: the Archive is an observer too. Lore is never made into a case, because lore is flat fact and has nothing to grade.

## Where it lives, and how it stays alive

- **Home:** one reader's page outside the Codex collection, because a Codex entry is canon-for-its-author and needs an in-world author, which this page doesn't have. It is reached through derived navigation (the Codex index and the site's reading aids), never through a link added to Sen's prose, so no published Codex page is edited. It is not a new repository, site or subdomain, so the `new-surface-test` stops at a page. Editions and tiers follow the pages it links to. Its reader-facing copy follows the `teaching-voice` skill.
- **Growth:** a case is added only when the record itself grades a claim, in a new Sen working paper, a chapter or another Codex entry. The game writes no prose and grades nothing on its own. If no new graded claim appears for months, the page is finished, not lacking. Reviews and sweeps don't report the absence of new cases as a gap. That rule keeps it from going the way of the photo games, whose recent work had become automated polish rather than his content (frozen 30 November 2026).

## What it must never do

- Add canon, including an in-world frame for the game itself, unless he chooses one (decision 2).
- Answer a mystery the record leaves open, or hint at the resolution of an unpublished beat (`story-bible-summary.md`, the run-ahead rule).
- Keep server-side state, accounts or scores, or show a leaderboard.
- Turn a grading into a verdict on the reader.
- Grow a separate engine or repository. Four-islands-quest stays a separate world (his *"Keep them apart"*, 1 November 2026).

## Decisions for Dermot

1. **Build it?** (a) Build a three-case deck now (cases 1, 3 and 4), and add case 2 and the absences deck when their sources can carry them. **Recommended:** the three cases come from text already filed and can be graded from their own sources. (b) Hold until more graded claims exist. (c) No game: the reading modes, threads and *Other ways on* already provide the interactivity.
2. **Framing and home.** (a) Out of world: a reader's page outside the Codex collection that says plainly what it is, reached by derived navigation, with no published page edited. **Recommended:** it needs no new canon. (b) In world: a Codex entry framed as a Survey Archive exercise, Strozzi's practice made a desk, which Sen's papers could then cite. That extends canon and needs his word under the 2026-08-25 rule.
3. **Any score?** (a) None: the desk's grading is the reveal, shown beside the reader's choice. **Recommended:** Sen says a grading is not a reproach. (b) A client-local tally of over-claims and under-claims, shown only to the reader. This is closer to the calibration scoring first pitched in chat on 7 December.

Building it, if ruled, is Opus work at his word (a page, a small script, a test), landed by `pr-landing`. Any reader-facing sentence beyond quotation and links goes past `style-critic` first.
