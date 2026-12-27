# Whole-story read for technical flaws and minor gaps — 20 November 2026

**His words, 20 November 2026:** *"look for technical flaws and minor gaps in the story"*.

Four Fable readers, one per block of seasons (S00–S01, S02–S04, S05–S10, S11–S14), read all 125 chapters on `origin/main` at `a0668c67`, with the lore and character pages each chapter leans on. They only read. Each finding quotes both sides of the clash; Opus spot-checked about half against the text and every one checked held. Kept mysteries were left alone on purpose. Nothing under `src/` is changed by this note.

**Overlap with #2021 (noted 20 November 2026, evening critic read).** This read was taken at `a0668c67`, before #2021 fixed the seams audit's slips, so check each row against the page before applying it. Already done by #2021: S0–1 #9; S5–10 #5 and #9; S11–14 #4 and #5; half of S0–1 #13 and of S11–14 #3. Superseded, since applying them would undo #2021: S0–1 #1's *"Three nights"* (the page now says *"Last night"*, right by C03's *"The morning after the grove"*) and S0–1 #14's *"two more"* (#2021 made the other side *"three colleagues"*). Left by #2021 with a reason: Kessler, Halvorsen's six and five, and S11E01C03's *"twice"*. S11–14 #2 still stands: the chapter logs shift 117 and the knocking began at 64.

**Kinds:** *flaw* (wrong), *unsupported* (asserted without ground), *gap* (missing). **Repair** is the cheapest edit; "prose" means chapter text only, "fm" means front matter (timestamp, description, canon_fact, image_alt). Paths are under `src/seasons/` unless shown.

## Needs his choice

1. **The stones on the line (S11–S14).** Survey side: a stone is set on the line every shift from shift 64 (`s11e02c03.md:146`, `s12e02c01.md:43-47`, `s12e02c03.md:182`), about 170 by S14. Deep side: the line holds three, then four (`s12e01c02.md:78`, `s12e01c06.md:99`, `s14e01c04.md:180`; S14E01 canon_facts *"The line keeps its four stones"*). (a) One clause each side on where each shift's stone goes, so only the first and the convergence stones stay on the line; or (b) the daily knock is made on the party's side of the squeeze, as `s12e01c02.md:40` already says, and Aravena comes through only on the convergence days. Item 2 below follows from the choice. **RULED 27 November 2026** (his *"(a) The one moves along"*, `critic-read-2026-11-26-loose-ends.md`). By then the text already kept the older stones in a row on the deep side, so the one clash left was where each day's stone lands: beside the last one (`s11e06c01.md:115`) or a hand from the feet (S12–S14). Ruled: the one on the line moves one stone along at every working time and stands at the row's end. One clause was added each side, at `s11e06c01.md:115` and `s12e01c02.md:42`.
2. **Through the squeeze or not (S12).** `s12e01c02.md:40` *"comes to the squeeze, not through it"* against the canon_fact at `s12e02c01.md:16` (*"carries a stone … through the squeeze"*). Settled by 1: (b) keeps `:40`; (a) strikes *"not through it"* and *"on their side"*, and *"lately"* at `s12e01c06.md:41`. **Settled before 26 November 2026:** `s12e01c02.md:40` now has the knocker come *"through the squeeze"*, which agrees with the canon_fact.
3. **The false zero's age (S10E01).** `s10e01c04.md:54` (*"zeroed on the certification date"*, three weeks ago) against `:70`, `:74` (*"for three years"*). (a) drop the duration at `:70`, `:74`; or (b) *"re-zeroed at each certification since"* at `:54`, with the C03 canon_fact to agree. **RULED 20 November 2026: option (a), applied** (his *"Yes, as recommended"*): *"three years of"* and *", for three years,"* struck at `:70`, `:74`; the C03 canon_fact already agrees.
4. **The sixth morning (S02E08).** Six objects collected on night passes can number only five by the sixth morning (`s02e08c01.md:63`, `:81-85`; she looks for *"her fifth object"*). (a) *"seventh morning"* and *"sixth object"*; or (b) five bags and five forms. **RULED 20 November 2026: option (a), applied** (his *"Yes, as recommended"*): both mornings now the seventh, and she looks for her sixth object; `characters/priya-nakamura.md:25` to match. Timestamp and canon_facts (a six-day observation) already agree.
5. **How long a Board season is (S01).** `s01e00c10.md:44` (*"seven and eight, and now … nine"*) against `characters/nuala-beirne.md:21` (*"seven, and seven, and eight"*), both from the same winter. Cheapest: the character page to *"seven and eight"*; one line saying how long a Board season is would settle the rest. **RULED 20 November 2026: the cheapest repair, applied** (his *"Yes, as recommended"*): the character page now reads *"seven and eight"*. No line defining a Board season's length was added; that would be a new fact, and it was not ruled.

## Seasons 0 and 1

| # | Kind | Where | What | Repair |
|---|---|---|---|---|
| 1 | flaw | `s01e03c03.md:77,81,87,167,173` vs `s01e02c01.md:44`, `s01e03c01.md:34` | Elvira has known Galahad about a week by the day anchors, *"three weeks"* and *"a fortnight"* by the prose; Aldera's *"Two nights ago"* (`:133`) is one short; same at `s01e03c06.md:89` | prose: spans in days; *"Three nights"* |
| 2 | flaw | `s01e03c05.md:180`, `s01e03c06.md:103` vs `s01e00c02.md` | Elvira remembers the sage with *"the stones and the glass"*, the superseded ritual version of *Out of Range* | prose: *"trusted with the search"*; drop *"the kind he wore for the glass"* |
| 3 | gap | `s01e03c01.md:50,64,78,94` vs `s01e02c02.md:62,78`, `s01e02c03.md:81-83` | The disclosure hands Elvira what she already knows. **Already in** `intake-2026-11-20-continuity-seams.md` | as there |
| 4 | flaw | `s01e01c03.md:106` vs `:42`, `:118` | Rook-7 counts 406 groups at 15 s (101 min) inside a 60-minute visit | prose: *"one hundred and six groups"* |
| 5 | flaw | `s01e00c12.md:106` vs `:42`, `:70` | The new *Zone* line *"read ten thousand times"* | prose: *"the first of those lines"*; canon_fact `:17` to match |
| 6 | flaw | `s01e00c05.md:10` vs `:82`, `:96` | Timestamp ends in winter 2814; prose runs to the summer of 2815 | fm: *"to the Summer of 2815"* |
| 7 | flaw | `s01e01c01.md:39`, `s01e01c04.md:78` vs `s01e01c02.md:94-96`, `s01e02c02.md:104` | Three incident reports are about the chronometers in two chapters and about vibration, condensation and shimmer in a third; Years 3–8 are not *"over eleven years"* | prose: *"a boundary symptom beside the discrepancy"*, *"the first eleven years old"*; drop *"Year 3"* |
| 8 | gap | `s01e00c10.md:58-60,104` vs `:114`; `characters/nuala-beirne.md:22` | The Sceir lamp is timed by day and *"lit at the hour"* at dusk | prose: *"She went up at the hour to see it turn"*; page to match |
| 9 | flaw | `s00e03c02.md:55` vs `s00e01c02.md:24` | Okafor, an analyst, becomes one of *"two pilots"* | prose: *"a pilot and an analyst"* |
| 10 | flaw | `s01e03c02.md:174,184,186` vs `:118-126` | Thorne reports the model withdrawn at eight; Rook withdraws it at 09:02 | prose: *"about ten"* |
| 11 | flaw | `s01e03c04.md:127`; `:81` vs canon_fact `:20` | *"four days ago"* should be five; *policy-triage* vs *policy-tragedy* | prose: *"five days ago"*; make the two words agree |
| 12 | unsupported | `s01e02c02.md:56,66` vs `:52`; `s01e03c02.md:198` | *"those three centuries"*: the record's 240 years is the entity's, three centuries the grove's | prose: *"those centuries"*, *"Two hundred and forty years"* |
| 13 | unsupported | `s00e03c01.md:68` vs `:36`; `s00e02c01.md:61` | Voss *"stood in rooms"* at Kessler Anchorage three years before he was commissioned; the *"fourth family member to sit across this desk"* was the only one to come | prose: *"I have read what"*; *"this desk had answered"* |
| 14 | flaw | `s01e01c03.md:70`; `s01e02c03.md:58`; `s00e01c02.md:30` vs `:64` | *"fourteen … mechanisms"* through four replacements; *"a third paper"* after three; *"three more"* officers against two | prose: *"five different movements"*, *"a fourth paper"*, *"two more"* |

## Seasons 2 to 4

| # | Kind | Where | What | Repair |
|---|---|---|---|---|
| 1 | flaw | `s04e02c01.md:10` vs `:78`, `:102`, `:110` | Timestamp *"eight days after"* the quarter's close; prose ends at the close | fm: *"the eight days before the quarter's close"* |
| 2 | flaw | `s02e01c01.md:67` vs `:33`, `:61-65` | Four stamps and a missing fifth become *"five stamps"* and *"the sixth one"* | prose: *"a fifth stamp … the fifth one"* |
| 3 | flaw | `s02e09c01.md:33` vs `:95`, `:103` | *"first night of the new month"* against slips *"dated the third"* | prose: *"third night"* |
| 4 | flaw | `s02e10c01.md:108`, `:128` vs `s02e03c02.md:57-59`, `s02e03c03.md:39,75,83` | Drithane misremembered: the refusal was in the yard and worked; Muffin was away weeks, not *"nine months"* | prose: *"refused once … in her own yard, and named once at a ramp"*; *"since the spring"* |
| 5 | flaw | `s03e02c03.md:65,75` vs `s03e02c04.md:73,75`, canon_fact `:18` | Six revisits against five (extends the seams list, which caught `:65` only) | prose and one canon_fact: *"five"* |
| 6 | flaw | `s04e02c01.md:66,68,90,106` vs `s02e01c01.md:103`, `s04e00c02.md:58` | Five-O still *"two years"* old fourteen months on | prose: *"three years"*, *"thirteen quarters"* |
| 7 | flaw | `s04e01c01.md:91` vs `:33-35` | *"Four registries"* where five were reconciled | prose: *"Four incidents"* |
| 8 | flaw | `s04e00c02.md:98` vs `:38`, `:86` | The second letter written *"before the day staff signed on"*, half an hour after they had | prose: *"before the first shift's filings"* |
| 9 | flaw | `s02e09c01.md:45` vs `s02e08c01.md:10` | *"in the spring"* for a summer test | prose: *"in the summer"* |
| 10 | flaw | `s04e02c02.md:96` vs `s04e02c01.md:80` | The reference-mass exchange credited to the metrology offices, not the task force | prose: *"the audit's and the two metrology offices' own checks"* |
| 11 | unsupported | `s03e02c01.md:18` vs `s03e01c05.md:53,71` | Wender's three rooms *"at Threshold"* when Shepherd was not there | canon_fact: drop *"at Threshold"* |
| 12 | flaw | `s02e03c01.md:113` vs `src/lore/planets/drithane.md:22` | *"annually"* for a crossing that comes twice an orbit | prose: *"every crossing"* |
| 13 | gap | `s02e02c01.md:103` | Tobble speaks in a children's-tier season with no gloss | prose: *"remarked, inward"* |
| 14 | unsupported | `s02e03c03.md:87` | *"a fifth person"* with no four on record | prose: *"a person"* |

Smaller, unranked: `s03e01c04.md:117` *"the officer's own classifier"* (the Hegemony's); `s02e01c02.md:34` a screen whose *"glow"* lights Larsen's face, and S02's handset, blotter and stapler, which may be Eden's register on purpose.

## Seasons 5 to 10

| # | Kind | Where | What | Repair |
|---|---|---|---|---|
| 1 | flaw | `s10e01c04.md:17,74,76` vs `s10e01c06.md:74`, `s10e01c07.md:70,74`, canon_fact `:18` | The wrong zero *"is a finding"* on day 16; the episode closes on *"We found nothing"*. C04 limits it (*"Not a finding about the ring"*), so an in-story reading may already hold; C06's *"until the day there was one"* is the sharper clash | prose and one canon_fact: *"a ground for refusal"* |
| 2 | flaw | `s05e02c03.md:115,119` vs `:189`, `src/lore/threshold-station.md:34` | Dock Seven *"eleven hours from anything"* and watched from Dock Seven's own gallery; 0410 against 0447 *"eleven hours stale"* | prose: detach the eleven hours from the station |
| 3 | flaw | `s07e01c03.md:68,70,92,98`; `s05e00c02.md:53,89,95` vs `src/lore/what-the-record-refuses.md:82-88` | *"second screen"* in the Archive; a nomination folded and *"the paper"*, against the refused screens and rigid unfoldable leaves | prose: *"leaf"*, *"slid … into"* |
| 4 | flaw | `s06e01c03.md:40`, `s06e01c02.md:66` vs `s03e01c01.md:11` | The Sentinel pulse credited to *"this station"* (Threshold); it was a world's, read at Halyx | prose: *"taught the Survey Corps"* |
| 5 | flaw | `s07e01c01.md:59,65` vs `s06e01c02.md:38`, `s06e02c01.md:67` | The stylus *"set down ten weeks ago"*; it went down on day 19 and again on day 53 | prose: *"set down over the citation"* |
| 6 | flaw | `s05e00c02.md:63` vs `:53`, `:75` | Flagship on the dock schedule four days ahead of a two-day flight she asked for that morning | prose: *"two days"* |
| 7 | flaw | `s05e02c01.md:12` vs `:95,103,117` | Description *"a morning later"*; prose four days | fm: *"four mornings later"* |
| 8 | gap | `s09e01c05.md:37,39,87,105` | Season 9's last chapter leans on the raven, the line and the countersign, shown only in S10E01 | prose: one orienting clause, and a link to S10E01 |
| 9 | flaw | `s10e01c02.md:12,69`, `s10e01c01.md:48` vs `s10e01c05.md:41,69` | *"the last days of the job"* five weeks before the job ends; two *"last days"* | fm and prose: *"the cutting"* |
| 10 | flaw | `s09e01c05.md:113`, canon_fact `:18` vs `s09e01c03.md:83` | *"told it fourteen times since"*: fifteen with Varn | prose and canon_fact: *"fourteen times before you"* |
| 11 | flaw | `s09e01c02.md:61` vs `:27,37`, `s09e01c04.md:51` | *"over three days"* at the plant; two | prose: *"over two days"* |
| 12 | flaw | `s10e01c02.md:37` vs `s10e01c04.md:38,44` | *"the third of six the humans' instruments hung from"* reads as six mounts; all six hang on mount three | prose: *"the third of six, the one the humans' instruments hung from"* |
| 13 | flaw | `s06e02c01.md:14` vs `src/characters/karla-wender.md:15,30` | Wender *"in her fifties"* in an alt; about 45–48 in 2831 | fm: *"in her forties"* if the picture allows |

## Seasons 11 to 14

Items 1 and 2 of this read are under *Needs his choice* above.

| # | Kind | Where | What | Repair |
|---|---|---|---|---|
| 1 | flaw | `s11e02c02.md:73,163` vs `s11e02c03.md:10,34-36,152` | First knock *"the morning after"* shift 58, logged as shift 64 | prose: *"sixty-two"*, *"sixteen shifts"*; C03 timestamp, `:34` and canon_fact to *"the second morning"* |
| 2 | flaw | `s12e02c01.md:47` vs `:51`, `s14e02c01.md:85` | *"A hundred and some shifts"* of knocking at shift 117 (53) | prose: *"Fifty-some shifts"* |
| 3 | flaw | `s12e02c01.md:147`, `s14e02c01.md:193`, `s14e02c02.md:55` vs `s11e02c01.md:10` | The eleven minutes placed in *"the first year"*; they were in the second | prose: *"second year"*, three places |
| 4 | flaw | `s13e02c02.md:37` vs `:69`, `s13e01c02.md:33,161` | Reciter there *"by the first calm"* with three weeks of log | prose: *"by the next calm"* |
| 5 | flaw | `s13e02c02.md:119` vs `:69`, `s13e01c02.md:16,43` | Emma files *"a location the court chose"*; the keeper chose | prose: *"the keeper chose"* |
| 6 | flaw | `s14e01c02.md:186` vs `s14e01c01.md:69,107` | The small ones' game reverses its rule: wrong guess *"came off"* | prose: *"stayed on"* |
| 7 | flaw | `s12e01c02.md:122` vs `s11e01c03.md:80`, `s11e01c04.md:18` | *"since before Carried-It-Sleeping was named"*; the name is the cause | prose: delete *"before"* |
| 8 | flaw | `s12e01c05.md:16-17,78,130` vs `s11e01c02.md:94`, `s12e02c01.md:43` | The squeeze's narrowest part is *"a hand wide and nothing goes"*, yet it is the daily way through | prose and fm: *"above the narrow, where the crack closes to a hand wide"* |
| 9 | flaw | `s11e01c01.md:16,36` vs a dozen lines in S11, S12, S14 | The Told keep no day, but say *"tonight"*, *"every day"*, *"that night"* | prose: *"this telling"*, *"every telling"*; none if the translation convention allows them |
| 10 | flaw | `s11e01c01.md:19` vs `:72,134` | Canon_fact: one telling of the first warm seep; prose: twice | fm: add *"twice"* |
| 11 | flaw | `s13e01c01.md:19` vs `:99,129` | Canon_fact *"gone at the hall's turn"*; the hall is straight and it goes at the fourth door | fm: *"at the fourth door on the left"* |
| 12 | unsupported | `s11e01c03.md:62,100` vs `s11e01c01.md:70`, `s11e01c02.md:82` | Carried-It-Sleeping *"watched the up-people twice"*; the page shows once | prose: *"once"*; *"had heard it go, from the squeeze"* |

## Applied, 20 November 2026

His *"Yes, apply them"*. Four Fable editors applied the single repairs in one pass, each re-reading every item against the text as it stood after #2021 and #2024; Opus reviewed the whole diff and tidied three wordings. 44 rows applied, 7 already fixed by #2021, 2 skipped on an in-story reading the continuity-seams audit had already ruled (*Left*): the six Halvorsen revisits (S02–S04 row 5) and Carried-It-Sleeping's two watches (S11–S14 row 12). Departures from the table, each smaller or truer to the text:

- S00–S01 row 1: the spans went to *four days*, *the first night* and *two days*; the *third week* phrases at `s01e03c03.md:167` and `s01e03c06.md:89` stand as the survey's third week. Row 14's *two more* was dropped: #2021 had already made the officers three.
- S05–S10 row 1: the S10 wrong zero is now *a ground for refusal*, prose and canon_fact; row 9 uses *with the job down to its snagging list* and *dated that shift*, because the cutting was already certified when the line was written; row 13 judged from the picture (grey hair, reads late forties).
- S11–S14 row 9: twelve swaps, Told speech and deep-side narration only; two read *now* where *this telling* would have repeated *telling*. The record-voice canon_facts and other deep-side *day* idioms were left.

The five choices above are still his.

## Found clean

The Founding Era dates and ages; Galahad's 2806/2814/2826 arithmetic; the dock clocks and the grove timings; the S04E02 mass arithmetic; S03E03C02's 160 agreements and relay round trip; S02E11's loop counts; Season 6's 19/34/53-day chain; the S10 day chain; *fourteen centuries* (1216 AD = 1416 UCSD); the S14 shift arithmetic (211 / 164 / 16 + 148; 219 / 156); the S11 count of sixteen; the three Below the Roof convergences detail for detail; the Told's body and senses against the 17 November design; rank bars, names and pronouns throughout.

## Weekly read, 29 November 2026 — S00–S01

The first weekly flaw read of the rotation (S00–S01, then S02–S04, S05–S10, S11–S14), on `origin/main` at `46194605`. Two Opus readers read every chapter of S00 and S01 in full, one taking S00 and S01E00, the other S01E01 to E06, with the lore and character pages they lean on. They left out everything applied, ruled or left above and in `critic-read-2026-11-26-loose-ends.md`. Opus checked every finding against the text. Fable was at 100% of its weekly allowance, so no prose was drafted. The prose repairs are parked for Fable (`F:\CLAUDE\TODO.md`, *Waiting for Fable*), and only number, date and front-matter fixes were applied.

**Applied (numbers, dates, front matter).**

| # | Where | Before → after |
|---|---|---|
| 1 | `s01e02c02.md:100` | *"at the failed ritual site three days ago"* → *"two days ago"*. The next evening, E03C01 says *"three days ago"* twice (`s01e03c01.md:34`, `:94`). |
| 2 | `s01/e02/index.md:18` | *"a day and a night at the Marsh Causeway"* → *"a day at the Marsh Causeway, a night in its grove two days later"*. This matches row 1. |
| 3 | `s01e05c01.md:92` | Syra's *"From the autumn"* → *"From the early winter"*. The reading was formed in S01E03C05, which is timestamped *Early Winter* (`:10`, `:104-110`). |
| 4 | `s00/e05/index.md:19`, `s00e05c01.md:12`, `src/characters/kirsi-lund.md:11` | *"held nine minutes at a pressure door"* → *"held nearly eight minutes"*. Nine was the board's estimate (`s00e05c01.md:75`); the hold came in at *"Seven minutes forty … Under."* (`:179`). |

**Parked for Fable (one-phrase prose repairs, each verified). Applied 30 November 2026 (#2245), all five as worded below; for row 7, `s01e02c03.md:41` reads *"set three overlaid traces on it"*; for row 9, the record gives Kilbride no transit between 2712 and the 2723 training flight.**

| # | Where | Before → after |
|---|---|---|
| 5 | `s01e04c01.md:176` vs `s01e01c02.md:113` | *"Restated on the seventh day"* → *"Restated at the first briefing"*. The line is in the first morning's briefing; the day-seven log (`s01e01c04.md`) has no such line. |
| 6 | `s01e04c01.md:178` vs `:42`, `s01e01c01.md:39` | *"the author of five documents"* → *"the author of two of the five documents"*. The desk wrote two responses; the survey office wrote the three reports. |
| 7 | `s01e02c05.md:35`, `:51`; `s01e02c03.md:41`; `s01e03c04.md:61`; `s01e02c04.md:33` vs `src/lore/what-the-record-refuses.md:87-97` | Displays shown projected (*"the harmonic trace projected above the table"*, and three more) and *"overhead strip lights"*. Repairs: *"on the table"*, *"laid … on the table"*, *"laid … out across"*, *"the room's light"*. |
| 8 | `s01e03c06.md:37` vs `:87`, `:107` | *"sit in a file for a week"*, when the finding had already sat a week → *"for a second week"*. |
| 9 | `s00e07c02.md:92` vs `s00e01c01.md:56`, `s00e01c02.md:68` | *"Kilbride had signed two of his predecessors' notes"*. She signed the 2712 note; the 2714 note was Fenwick's ship. Repair: *"signed one of his predecessors' notes in her time and could have recited both"*. Fable should first confirm that no transit she flew between 2715 and 2723 drew a note. |

**Put to him** (`open-questions.md`, *Weekly flaw read, S00–S01*). (1) When the grove model was withdrawn: the morning after (E03C03, E04C01) or three days on (E03C02, E04C02). (a) is recommended: bring E03C02 and E04C02 to the morning after. (2) Syra's *"three words"* are two words, counted eight times. (a) is recommended: *"two words"*. Both were settled (a) by Fable on 30 November (#2243) and applied the same day (#2245).

**Dropped.** S00E07's *"fourth visit"* and *"fourth entry"*: they read as the fourth family's page, which agrees with the log's *"Fourth family member received"* (`s00e07c01.md:109`). The lit board and wall screen of S00E05C01: the refusals are stated for the 29th century, and 2723 is not ruled. Aldera's *"I have not met that unit"*. Nuala's *"a third one by the spring"*. The report numbering, which is 20 November row 7 ground.

**The improvement** (next-improvement, on the block).
- **Good and must not move:**
  - Rook-7's withdrawal *"in the same file … at the same level of detail"* (`s01e03c02.md:120`).
  - The Sceir register arithmetic, carried unbroken from E01 to E06.
  - Syra's line between a reading and a finding (`s01e03c05.md:108`).
  - The Founding Era date chain.
  - The counted texts of S00.
- **Lacking:** the S01E02–E03 day chain is never stated on the page. It has now produced three slips across two reads.
- **The one improvement:** a derived clause at the head of S01E02C02 placing the grove two nights after the failed circle. It is written up as proposal 3 in `open-questions.md` and parked for Fable, to land awaiting his read.

**Found clean.**
- **S00:**
  - The Founding chain (2712/2714/2715/2719/2722/2723).
  - Voss's nine years; Drey's ages and spans; Kirsi at sixteen.
  - The Halyard vote (12–2, then 8–4–2 of 14).
  - The counted texts, word by word.
  - Deadwater's 2805 to 2826 and its 8,760 launches.
  - Wender's ages.
- **S01E00:**
  - The Counterpane day chain to summer 2815.
  - The C07 hour chain.
  - Varga's 14 of 20 nights.
- **S01E01 to E06:**
  - The clock readings; the 106 groups; the tide.
  - The register's 217 years, fourteen attendants and five movements.
  - Watches 40, 41 and 47, and the 103 watches.
  - The station's thirteen years.
  - Galahad's and Elvira's chains.
  - The 04:41:07 + 11 min severance.
  - The twelve days of E04C01.
  - The seven weeks of E05C01.
- **Throughout:** ranks, names and pronouns.

## Weekly read, 6 December 2026 — S02–S04

The second weekly flaw read of the rotation, on `origin/main` at `b7331893`. Three Opus readers read every chapter of S02, S03 and S04 in full, one season each, with the lore, glossary and character pages they lean on. They left out everything applied, ruled or left above, in `critic-read-2026-11-26-loose-ends.md`, in the seams intake and in the S02E10C01 intake of 3 December. Opus checked every finding against the text. Fable was at 19% of its weekly allowance and drafted the prose repairs.

**Applied.**

| # | Where | Before → after |
|---|---|---|
| 1 | `s03e02c04.md:100`, `src/start/index.md:240` | *"three words"* → *"two words"*. These are leftovers of the 30 November ruling on Syra's *Survives correction* (#2245). |
| 2 | `s02e01c02.md:58` (Fable) | *"before leaving Eden"* → *"before leaving the bureau"*. He goes up Eden's own lift to the Chief Commissioner (`:42`, `:58`), and S02E01C03:94 has the form leave Eden only afterwards. |
| 3 | `s02e03c03.md:87` (Fable) | *"by the evening shift"* → *"by the next day's evening shift"*. `:79` gives the specimen one full day in the laundry after the unloading. |

A separate Opus counter-critic pass judged rows 1 to 3 improvements.

**Drafted and withheld.** Two folds were drafted by Fable and then reverted on the counter-critic's verdict, CHANGE, not improvement:
- `s03e02c04.md:106`, *"She folded the sheet once."*
- `s04e03c02.md:48`, *"a folded leaf … opened it against the board"*.

The record leaf is *"stiff"* (`src/glossary/record-leaf.md:18`), and its plain line likens it to *"stiff pale paper"*. The *"thin rigid sheet"* of `what-the-record-refuses.md:89` is a display. Canon folds leaves elsewhere: S09E08C01:42 and :126 have a leaf *"folded once"*. Whether a leaf folds is a rule he has not made, so it is put to him rather than applied one passage at a time.

**Put to him** (`open-questions.md`, *Clear (S04E05C01)*):
- **The sixty-two clear days.** Under the stated rule, every day off a habitat's deck is clear, which is more than the figure the five files give *"between them"*. (a) is recommended: make *clear* the rest day the guidance owes, which `:91` already says, so that no number moves.
- **Whether a record leaf folds**, with the four folded leaves in S03E02C04, S04E03C02 and S09E08C01. (b) is recommended: a leaf may be folded once, which moves no chapter.
- **The week's improvement**, as a proposal (below).

**Ruled 6 December 2026** (*"All as recommended"*): all three as recommended, the clear days (a), the leaf (b) and the improvement (a), applied in #2373; record in `open-questions.md`, *Clear (S04E05C01)*.

**Dropped**, each on an in-story reading:
- S03E07C01:60 *"two winters ago"*, meant loosely as about two years.
- S04E07C01:59 *"since the winter it was opened"*. The task-force file could have been opened in the winter after the late-autumn handover.
- S02E08C01:35 *"twice a competent adult"*, the second time being a boy of eight. This is the floor's joke in Nakamura's telling.
- Readers' own drops: S02E10C01's night-before-day count, S02E02C01's *"again"*, Achebe's plait, S03's *"by report"*, S04E02's *"a month"*, and the E07 screen lines, which are the S02 motif paid off.

**The improvement** (next-improvement, Opus, on the block).
- **Good and must not move:**
  - The refusal at the ramp, and *"But the tin had stopped at fourth"* (`s02e13c01.md:168`).
  - S03's close on Sohrel's line (`s03e07c01.md:82` against `s03e01c01.md:62`).
  - Tamura's statement of use (`s03e05c01.md:76`).
  - The remarks line across three threads, with Barsik's second note (`s04e07c02.md:63`).
  - HC-2290 left unresolved (`s04e02c01.md:101`).
- **Lacking:** a route from the block's paper to the page that explains it. The paper-or-leaf line is ruled (`record-leaf.md:30-32`, #2220), but no chapter in S02–S04 shows the entry in its *From the Archive* block, and *"The object is not paper"* on the refusals page does not link it.
- **The one improvement:** link that phrase to the entry, and add `related: "Record Leaf"` to S04E07C02. It is lore and front matter, not prose, so it is put to him as proposal (a), not applied.
- **Runners-up:**
  - The one lit face in the block, *"the glow of it on the man's face"* (`s02e01c02.md:34`). The 20 November read left it as possibly Eden's register.
  - A page for Commissioner Anselm Duarte.

**Found clean.**
- **S02:**
  - E01's six days and four stamps.
  - E02's doors 14 and 15.
  - E06's fourteen objects.
  - E08's seventh morning.
  - E09's twelve nights.
  - E11's 108 loops and 2671 + 23.
  - E12's lag series and six occurrences in nineteen days.
  - E13's nine pairs of hands, and Lev from 8 to 18.
- **S03:**
  - The file counts 411, 412 and 590–593.
  - The E01 day chain.
  - 33 days and 66 initials.
  - 160 agreements, and the relay round trip.
  - The carry's thirteen days.
  - The 2,214 streams.
  - The 68–73 s period.
  - Ranks and tabs.
- **S04:**
  - E00's rota and ninety minutes.
  - The 193 people.
  - The S04E02 mass and quarter arithmetic.
  - 26 + 29 + 157 = 212.
  - The E04 spin (600 m, 77 m/s, a raven at about 11 m/s).
  - 29 + 19 + 14 = 62.
  - E07's eight closes and stamps.
- **Throughout:** names, ranks and pronouns.

## Weekly read, 13 December 2026 — S05–S10

The third weekly flaw read of the rotation, on `origin/main` at `5d7365ba`. Three Opus readers each read two seasons in full, with the lore, glossary, codex and character pages they lean on: S05–S06, S07–S08 and S09–S10. They left out everything already applied, ruled or left above, in `critic-read-2026-11-26-loose-ends.md`, in the seams intake and in the S08E08 and S09E08 intakes. Opus checked every finding against the text. Fable was at 28% of its weekly allowance and made the one prose repair. The refusals page now lives at `src/story-engine/what-the-record-refuses.md`.

**Applied.**

| # | Where | Before → after |
|---|---|---|
| 1 | `s07/index.md:20` (page intro) | *"The final published season, and the one this site works hardest not to spoil"* → *"The season this site works hardest not to spoil"*. Seasons 8 to 18 are published, and S15 carries the Dock Seven line on. |
| 2 | `s06e06c01.md:24` (fm pov label) | *"Chief Ranger Arashobal"* → *"Chief Arashobal"*. In late autumn 2831 she is the High Captain's chief of staff. *Chief Ranger* is the working title of a Chief who commands a general operations department (`lore/star-rangers-command-hierarchy.md:42`), and she gave hers up in S05E00C02 (*"The rank stays Chief."*, `:83`). This matches the S05E02C01 label. |
| 3 | `s06e04c01.md:50`, `:232` (Fable) | *"The panel is behind the bench"* → *"The panel is at the near end"*; *"Behind the bench the exchanger"* → *"At the near end the exchanger"*. Hale's walk starts at the panel, which reads setpoint to thirty paces, and the warm comes at about thirty-six of forty. The bench is at the far end, inside the warm (`:110`). `:64` stands. |

**Put to him** (`open-questions.md`, *Weekly flaw read, S05–S10*):
- Wender's audit carries Syra's name before Syra signs it (S07E07).
- The final certification is not the first one's words *"to the stroke"* (S10E07).
- *"Every one of"* the fourteen against Shepherd in S04E00C01 (S09E01).
- *"Six lines"* against the page's *"four"* (S09E01C03).
- The window port in two pictures, against *"no window"*.
- The week's improvement, as a proposal.
- Recorded as owed image work, already ruled: the timber hives of `s08e08c01.jpg`.

**Dropped**, each on an in-story reading:
- S05E03C01's unaccounted hour at the standoff: the far face is wanted *"in clean light"*.
- *"Four clean lines"* of grounds (S05E06, S06E02): loose phrasing.
- The marking cloth *"on the wood above"* (S08E01): the bee's own sense of direction.
- Smith's *"Four"* notified works (S10E02C01:81) against the contractor's notice of S10E06C01:94: the fifth is the one she *"had read, and filed"*, and that is S10E06's point.
- *"certified something and filed it"* (S09E01C01:66): it reads as general.
- *"could tell nobody"* on the eighth day (S10E01C06:87): written, but not heard.

The readers' own drops are in their reports, not repeated here.

**Outside the block, noted:** the *Life of Saint Aoife* codex is headed *"IN THE YEAR 1216"* as Brother Daire's account, yet it records her death in 1241. This is for the read that covers the codex.

**The improvement** (next-improvement, Opus, on the block).
- **Good and must not move:**
  - The Season 6 day chain (19, 34, 53, 63), with its weekdays.
  - Rook-7's counts on the S07 sheet (41 lines; 1,096 delivered and 1,095 copied).
  - Hale's four readings, *"no two alike"* (`s06e04c01.md:230`).
  - The S10 crossing arithmetic (40 + 90 + 10 = 140 against 131).
  - S09's Aoife count, fourteen before Varn.
- **Lacking:** a way on from Season 7. Season 15 opens *"in the years after Season 7"* and links back, but Season 7's page does not link forward, and its season-nav leads into Season 8, another thread.
- **The one improvement:** one sentence and a link on the S07 page. It is reader-facing copy, not prose, and it is put to him as proposal (a), not applied (the 6 December precedent).
- **Runners-up:**
  - The no-window pictures, item 5.
  - The final certification's words, item 2: it is the S05–S10 closing passage, and it should read true.

**Found clean.**
- **S05–S06:**
  - Wender's rank chain.
  - Kane's fifteen hearings and forty lines.
  - The S06 day and weekday chain.
  - 0538 + 11 = 0549, with 0551 outside the terms.
  - The 160 agreements.
  - S06E04's 21 to 57 days and its readings.
- **S07–S08:**
  - The funeral's 1349 to 1412.
  - 41 lines kept, struck and flagged.
  - 1,096 and 1,095.
  - Rook-7's five and six years.
  - The candles (260), hives and children's night.
  - Ages 110 and 31 years.
  - The WEB scripture.
- **S09–S10:**
  - Days 1 to 31 and 87 to 96.
  - The Aoife count and 1241 AD.
  - Nine of fourteen above Field Officer.
  - The crossing's 140 against 131.
  - The light and heavy ways round the ring.
- **Throughout:** names, ranks and pronouns.

**Ruled 13 December 2026** (his *"Yes, agreed"*): all six as recommended. Items 1–4 and the improvement were applied the same day. Item 5 is ruled, and the image edit is owed. The record is in `open-questions.md`, *Weekly flaw read, S05–S10*.

## Weekly read, 20 December 2026 — S11–S14

One Opus reader, working with one helper per season, read every chapter of S11 to S14 in full on 20 December 2026, with the episode indexes and the pages the chapters lean on. Opus checked each finding against both texts. Nothing in the block names a Levril or a Celestial. A check of those two definitions, asked for in the session, is recorded under *Outside the block* below.

**Applied** (single repairs that change nothing that works):
- `s14e01c04.md:19` (canon fact): Stone-First's answer has come in time *"on every working time since the first stone"* → *"… since the first stone but one"*. The exception is S11E05, where it came late (`s11e05c01.md:18`, `:101`).
- `s14e02c02.md:12` (description): *"the one given two years ago"* → *"the one given a year ago"*. This matches its own canon fact at `:19` and `characters/nakagawa.md:31`. The order was given in the third year, in S12E02C03.
- `s12e01c05.md:12`, `:18` (description, canon fact): Stone-First *"on the line"* → *"at the foot of the crack"* / *"at the foot of the squeeze"*. The prose has Stone-First step off the line, for the first time (`:52`, `:160`).
- `s11/e02/index.md:28`: *"And the morning after"* → *"And the second morning after"*. This is the 20 November repair to `s11e02c03.md`, which the index had missed (Fable, one word).
- `glossary/photographic-beings.md:27`: *"at a place the court chose"* → *"at a place the court left to the keeper"*. This follows `s13e01c02.md:16` and `s13e06c01.md:47` (Fable).

**Put to him** (`open-questions.md`, *Weekly flaw read, S11–S14*):
- The instrument log's *"three weeks"* against the harbour's *"a week"* (S13).
- The week's improvement, as a proposal.

**Dropped**, each on an in-story reading:
- The *"glowing things"* in the up-people's hands (S11E01): lamp-lit handsets seen from the dark.
- The small one *"out of the crack onto the silt"* (S11E01C04): one map holds.
- *"Some weeks back"* for about 53 shifts (S12E06C01:83): about 18 weeks.
- *"For the first time it says how many"* (S12E07): the handheld log form begins at shift 142.
- *"Recurred seven times"* (S12E02C01:17): seven in all.
- *"Four years"* against *"three"* within the fourth year (S14): rounding.
- *"Since the first month"* against *"from the third month on"* (S11E02, S14E04): the boulders were logged from the first, and the interval measured from the third.

**Outside the block, found in the session:**
- `glossary/celestials.md:29` still presupposed monsters and *"other meta-dimensional beings"*, against the 10 December ruling (`CLAUDE.md`, *The Unfounded are re-derived*) and `glossary/levril.md:24`. The two sentences are repaired at the smallest edit (Fable). That Celestials act on an operation, never on a being, and that nothing above the Levrils is involved below the threshold, both stand.
- `glossary/cosmic-cascade.md:9` (plain): Champions *"chosen by Levrils"* → *"chosen by Levrils or by Celestials"*, matching the same page's `:31` and the 8 December ruling.
- The rest of the Celestial and Levril definitions agree across the glossary, the lore and the chapters. The lower Levril rank was renamed Lower Levrils the same day, at his word (#2965).

**The improvement** (next-improvement, Opus, on the block).
- **Good and must not move:**
  - The Told's rule that a telling is settled by who was there, and kept whole across three seasons: S14E07's first telling told again *"without a word of it moving"*.
  - Each S13 episode is whole on its own, with three records of one day in E08.
  - The S14 log arithmetic: 164 entries over two years.
  - Stone-First stepping off the line once, in S12E01C05.
- **Lacking:** a way forward through the Below the Roof thread. Seasons 12 and 14 link back but not forward, and the season navigation leaves the thread.
- **The one improvement:** one linked sentence on each page, put to him as proposal (a), on the 13 December precedent.
- **Runners-up:**
  - S13's instrument-log interval, item 1.
  - Nothing else: the block is otherwise clean.

**Found clean:** apart from the items above, the reader reported nothing against the S11 to S14 chapters. The near-misses it checked and dropped are listed above.

## Weekly read, 27 December 2026 — S15–S18

The first read of this block, on `origin/main` at `274d4172`. Four Opus readers, one per season, read every chapter in full with the episode indexes and the pages the chapters lean on. Opus checked each finding against the text. Fable was at 51% of its weekly allowance and made the prose repairs. A separate Opus counter-critic read the diff: ten improvements landed, two changes withheld.

**Applied.**

| # | Where | Before → after |
|---|---|---|
| 1 | `s15/e01/index.md:18` | *"the oldest entry in it"* → *"the oldest open entry in it"* (`s15e01c01.md:178`; certified gauges were in the log before hers, `s07e04c01.md:154`). |
| 2 | `s15/index.md:20` | *"Each chapter gives a season of the year"* → *"Most chapters give a season of the year"*. The timestamps of Episodes 7 and 8 give none. |
| 3 | `s15e01c01.md:156` (Fable) | *"we have each written down what it was"* → *"we have each said what it was"*. Toval *"wrote none of them down"* (`s07e04c01.md:84`). |
| 4 | `s16e07c01.md:14`, `s16/e07/index.md:18` | *"Three counts"* → *"Four counts"*. Four are read out and printed (`:304-364`). |
| 5 | `s16e04c01.md:118` (Fable) | *"late once, by forty-four minutes"* → *"late twice, once by forty-four minutes"*. Shift 72 is logged *"Answered, late"* (`s11e06c01.md:45`). |
| 6 | `s17e05c01.md:40` (Fable) | *"He had asked nothing on those days"* → *"He had asked nothing with any of them"*. He put questions on two of those days (`s17e02c01.md`, `s17e03c01.md:262`). |
| 7 | `s17e06c01.md:93` (Fable) | *"the first he had carried down that was addressed to the one he read it to"* → *"the second the gate had addressed to the one he read it to"*. The gate's return was addressed the same way (`s17e05c01.md:138`). |
| 8 | `lore/antariksha.md:57` | *"The holder had not been charged"* → charged on the three in the late spring, to be heard in the summer (`s17e07c01.md:18`). |
| 9 | `s18e06c01.md:12`, `s18/index.md:36` | *"on the evening the house reckons its month"* → *"on the day …"*. The asking is answered in the afternoon (`s18e06c01.md:198`). |
| 10 | `s18/index.md:17` | *Teach na Faire* now links to its new lore page. |

**Drafted and withheld**, on the counter-critic's verdict, CHANGE:
- `s16e07c01.md:24` (canon fact), *"where any of the four went"* → *"went next"*. `characters/nakagawa.md:81` says *"It has Nakagawa next"* on Lentane, so the new word collided with it. The line reads as the day of the lift.
- `s18e05c01.md:121`, *"said twice in her hearing in one day, in the same words"*. At the table Ailbhe heard the statement, then Conall's question answered *"in the same words"* (`s18e01c01.md:118`), which can be the two.

**Put to him** (`open-questions.md`, *Weekly flaw read, S15–S18*): the turn-about order on the day after the closure (S15E06C01); how the unit knew the pillar (S17E07C02); the box nobody has asked to see (S17); the words on the quarter's sheet (S17E07C01); and the week's improvement. **RULED 27 December 2026, *"All as recommended"*, (a) on all five.**

**Dropped**, each on an in-story reading or a ruling:
- S15E06C02:121, *"It is three nights"*, said before the third night's visit: the span of the watch he is reporting on.
- S15E08C01:183, Asteria hearing Tobble at the table she sat at: she has left the room, unsaid.
- S15E02C01:167, *"nothing under it from the person who made it"*: her own minute is on the station's file, not the Council's.
- S16E07C01:126, the imager at the far wall *"since before the first knock"*: its place, spoken of loosely.
- S16E04's index, *"one knock"* for two shifts: the one the page is about.
- S17, *"on the day it became so"*: the day it reached him.
- S18E04C01:163, *"no column for what he thought"*: a deliberate echo of S08E08C01:131.
- S18E05C01:77, the bakehouse's *"paper"*: some houses keep plain paper by choice (10 December).
- S18E07C01:62, *"asked her nothing about the count"*: *"From this room"* asks about the chair.
- S18E01C01:172, others who sat in the vigil room: no page says a sitter never had company.

**The improvement** (next-improvement, Opus, on the block).
- **Good and must not move:**
  - The first word and its return (`s17e01c01.md:122-128`, `s17e07c02.md:140`).
  - The last entry ending on four names and where each stood (`s16e07c01.md:352-374`).
  - The pen that stops, and the panes looked at one by one (`s18e07c01.md:186-192`).
  - *"One entry was warm, and the next had no place to read"* (`s15e06c01.md:201`).
- **Lacking:** the reference pages stop one episode before Season 17 does. Halcyon's page sends the reader to the Kernel page for *"the matter at length"*, and that page and *Uncommissioned* still said *"Its custody is not settled"*.
- **The one improvement:** one derived paragraph on the Kernel page and a matching sentence on *Uncommissioned*, drafted by Fable from the canon facts of S17E07C01. It was already recorded as owed in that episode's intake. It is in its own pull request, awaiting his read.
- **Runners-up:**
  - Larsen's page holds nothing of Season 17, though he has a viewpoint in five of its seven episodes. The same intake lists it as owed, with a clause for `commissioned-standing.md`.
  - *Closing count* is explained only inside Season 18. One sentence on the Survey Corps page would carry it.

**Found clean.**
- **S15:** the day chain of E06; the counts of E08; the clock from 0447 to 0551; the quotations from S05 to S07.
- **S16:** knocks, darks and handheld by their three rules at every shift named; the years; the last knock told from both sides.
- **S17:** the masses (540 + 72 = 612, 655 − 612 = 43, 39 + 4 = 43); the stamp's clock; the bells and keepers; the gate's cases (60 − 52 = 8, 8 × 3 = 24).
- **S18:** the count from night 1 to night 181 against every reckoning, letter and season; the sitters, books and glasses; the Reading word for word.
- **Throughout:** names, ranks and pronouns.
