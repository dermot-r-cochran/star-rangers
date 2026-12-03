# Intake: how a Ranger's standing is proved where news is slow — 3 December 2026

**Status.** CONFIRMED by Dermot on 3 December 2026, verbatim: *"Approved"*, on draft PR #2310. The six recommendations and the design note stand; nothing is open. Three decisions RECORDED from Dermot on 3 December 2026, made in a conversation about post-quantum cryptography that started as a tutoring session. The design that follows from them was DRAFTED by Fable the same day as world-building design (the 29 November 2026 split), in `story-bible/credential-design.md`. Opus checked its computed parts. Nothing is written to `src/`, and nothing is canon until a chapter needs it.

## His words

Dermot, 3 December 2026, verbatim, each answering a question put to him:

1. Asked what happens on a world twenty light-years away when a stolen Ranger signing key is revoked but the revocation can only travel at courier pace:
   > It stays trusted until the news arrives; keys expire quickly
2. Asked who renews short-lived keys on the frontier, given three options (a stack of pre-issued keys, a regional issuer, threshold signing):
   > Threshold signing, with Planetary Representatives as signers
3. Asked what a Ranger does in a sparse region while waiting for a renewal (stand down, act under the expired key, or a different threshold):
   > They act under the expired key, logged for review

4. After approving the design, unprompted:
   > The mathematics behind Cryptography would be universal up to the mathematical regime of a Metawright

   Recorded at his choice (*"Option 1, add it to this PR"*) as a derived section, *How far the mathematics reaches*, in `credential-design.md`, written on Opus because it applies existing scope rules and designs nothing. It separates three layers. The theorems are settled by the Metawright and hold across its regime. The machines that can exist are settled by physics. Whether a scheme is safe needs both. Only information-theoretic security, the courier-carried pad, holds wherever the mathematics holds. The worked case is Counterpane, where the record's quantum computers do not work (`src/lore/counterpane-archecluster.md`). It asserts no event across a Metawright boundary.

5. Asked which way Counterpane's correlations differ from ours:
   > Counterpane's correlations are stronger than quantum

   Recorded at his choice (*"Option 1, add it to this PR"*) as an **extension** of `src/lore/counterpane-archecluster.md`: one sentence in *The Other Kernel* saying the joint statistics are more strongly correlated than our kernel permits and still carry no signal. Before the edit, the page and the six chapters and one Codex entry that mention Counterpane were searched, and none of them states a direction (`s03e02c02` to `c04`, `s03e04c01`, `s03e05c01`, `s01e00c05`, `the-width-before-the-reading.md`), so no published sentence changes. The page is not locked. Its line *"a different composition rule, not a looser one"* still stands, for the reason given in `credential-design.md`.

6. Unprompted, after Counterpane was settled:
   > Weaker-than-quantum correlations in a different archecluster

   Told that two published pages call Counterpane *the one other archecluster* the record has surveyed, he answered:
   > It is a question of what year in which the second archecluster was discovered

   Given three choices (after 2837 UCSD with the year open; a fixed year after 2837; a year between 2828 and 2837), he chose:
   > Option 1, after 2837 with the year open

   Recorded in `credential-design.md`, *A second discrepant archecluster, weaker than ours*. The dates were measured first. Counterpane is surveyed by 2828 UCSD (S03E02 runs from 2828 into 2829). The latest published chapter timestamp is 2837 UCSD, and the timeline reaches 2835. Nothing published changes. Which weaker kernel it has (real-number or classical-like) is open and can wait for the chapter.

## Measured before drafting

- No page in `src/` or `story-bible/` mentioned cryptography, keys or signatures in this sense on the day (a search for `cryptograph`, `encrypt`, `cipher`, `one-time pad`, `quantum key` and `signature scheme` found only *cipher* used for a people standing in for an Earth group).
- There is no faster-than-light communication (`src/lore/ftl-mechanics.md`; `src/lore/timekeeping-and-the-common-record.md`). A harmonic corridor advances a vessel *on the order of one light-year per day*, a ceiling and not a floor (`ftl-mechanics.md`, *Range and Pace*), so every latency in the design note is a minimum.
- Planetary Representatives are serving Rangers in the Liaison Corps, holding the roles of liaison, representative and recruiter (`src/lore/planetary-liaisons-and-recruiters.md`). Signing renewals would be a fourth role, which the design note names as an extension.
- The Corps holds authority over Rangers and Ranger certifications and nothing outside them (`src/lore/star-rangers-command-hierarchy.md`, *What the Rangers Are Not*). So a key attests standing, never jurisdiction.

## Opus's check of the figures

The design note's arithmetic agrees, at the record's ceiling of one light-year per day. News over *d* light-years takes at least *d* days. A renewal waits for the *k*-th nearest Representative, at *d(k)* days one way or 2 × *d(k)* if it has to be asked for (3-of-5 with the third-nearest at 15 light-years: 15 or 30 days, 60 at half the ceiling pace). A stolen key stays trusted at a world *d* light-years away for at most the lesser of *d* days and the key's remaining lifetime. A key lifetime shorter than the renewal round trip would leave every Ranger in the region expired, which is the case decision 3 answers. One choice in the note is Fable's, not his: whether Representatives sign renewals on a schedule unasked or on request. It is named there and listed below.

## Open, his, as choices

Six questions, each with a recommendation marked, are in `credential-design.md`, *Open questions*: the threshold (per region with a Corps-wide floor of 2, recommended), the key lifetime (a multiple of the region's round trip, recommended), who reviews the log (the Ranger's own corps routinely and the Provost Corps where conduct is disputed, recommended), what an expired key may do (everything except sign another person's credential, recommended), other peoples' schemes (not established, recommended), and whether a public page is owed (not until a chapter needs it, recommended). None is a genuine dilemma, so the recommendations stand unless he overrules them. The scheduled-or-requested question and the undefined notion of a *region* are also open.

**Commits the record to:** nothing until a chapter needs it.
