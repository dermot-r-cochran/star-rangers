# Intake, 30 December 2026: Dock Seven, a location page

No question is put to him here, so `open-questions.md` gains no entry. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and the pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/dock-seven.md`, titled *Dock Seven*: the furthest dock out at Threshold Station, with its pressure seal and inner hatch, its two chronometers, its watch desk and log, its outer gallery, and the people the chapters put on its watch. The dock is in the `location:` line of nine chapters (S01E01C01, S01E01C04, S03E01C05, S03E02C02, S05E06C03, S06E01C02, S06E04C01, S06E07C01, and S06E06C01 for its approach), counted by search. A tenth, S06E03C01, has *"a Dock Seven reached from them"*, which is not the dock and is not drawn on. Until now the dock had one section on the Threshold Station page. The page is the place. For what the forty seconds are as a reading it links `src/lore/threshold-station.md` and `src/lore/lunasa.md`, and for the loss of 2831 it links the timeline entry.

**It designs nothing.** It invents no person, date, figure, custom or mechanism. Where it says in the Archive's voice something a chapter gives in one character's block, the statement is listed below as chosen. No chapter is edited and no `canon_facts` change. Six published pages gain a link to it and nothing else. It borrows one filed picture. No image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from another session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a fill choice under that direction. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what the record already tells.

## The rulings the page was written to

These are his, recorded elsewhere, and are not relabelled here.

- **What answered at Dock Seven stays off the pages** (11 December 2026, `intake-2026-12-11-dock-seven-dragons.md`, read in full so as to publish nothing from it). The Archive keeps its three accounts and adjudicates none. The page says nothing of what answered. It does not use the witnesses' word, names no kind of being, describes none of the three accounts, and carries no `levril` tag.
- **The cause of the forty seconds is not established** (`threshold-station.md`, *What Is Not Established*; S01E06C01, `canon_facts`). The page says so once, in the station's page's terms, and explains nothing.
- **Two clocks of one kind on one wall cannot differ; the comparison is the shore against Lúnasa's standard** (13 November 2026, `CLAUDE.md`, *A contradiction that makes no sense is fixed*; `lunasa.md`). The page gives the right-hand instrument as the repeater and the left-hand as the station's own, as both pages do.
- **The tapers are a boundary phenomenon, not fauna** (10 December 2026, his *"A, as recommended"*). The page gives them in the chapter's words.
- **The coast stays unnamed** (`earth-2826.md`). The page says *on Earth*.
- **Dates are absolute.** The *Report 7 (Year 3)* numbering of S01E01C02 is the standing exception that waits on him. The page uses neither those numbers nor a relative year.
- **The clocks' form** (6 and 19 November 2026, `open-questions.md`): sealed housings with a matte, unlit readout. The body of the page says *chronometer*, *instrument* and *reading*, and never *face* or *dial*.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` and `style-critic` skills; S01E01C01 to C04, prose and `canon_facts`; S06E04C01; `src/lore/threshold-station.md`, `lunasa.md` and `sceir-light.md`; the pages of Dorrit Hale, Mera Soln, Pren Halvard and Meret Kolhaas; `src/codex/incident-report-001.md`, `maintenance-log-day-49-dock-seven.md`, `dock-seven-night-watch-addendum-day-52.md`, `dock-seven-loss-adjustment.md` and `dock-seven-material-account.md`; the three timeline entries on the drift report, the survey's arrival and the Last Stand; `intake-2026-12-29-sceir-light.md` (the form of this note) and `intake-2026-12-11-dock-seven-dragons.md`.

By `canon_facts` and by passage, found by search (`grep -i` for *dock seven*, *chronomet*, *watch log*, *gallery*, *viewport*, *hatch*, *exchanger*, *outer dock* across `src/seasons`, `src/lore`, `src/characters`, `src/codex`, `src/glossary`, `src/timeline` and `lib/season-backs`): S01E02C03, S01E04C01, S01E04C02, S01E06C01, S03E01C05, S03E02C02, S03E03C01, S05E00C02, S05E06C03, S06E00C01, S06E01C02, S06E02C01, S06E06C01, S06E07C01, S07E01C03, S07E04C01, S07E06C01, S07E07C02, S15E01C01 and S15E06C01; `src/lore/sufficient-cause.md`, `hyperfold-yield-combine.md`, `boundary-zones.md`, `concordant-membranes.md` and `the-archive.md`; `src/glossary/instrument-drift.md` and `general-operations.md`; the pages of Arashobal, Toval, Rook-7, Cors Delveyne and Tissadelle Shepherd; `src/codex/rook-7-first-week-log.md`, `the-short-stair.md` and `the-warm-edge-correlation.md`; `open-questions.md` at its entries on the Day 47 closure and on *Instrument Drift*; `images.md` and `image-prompts.md` on the borrowed picture.

**The tier of each source.** Every chapter read is in Seasons 1, 3, 5, 6, 7 or 15, which `lib/storyline-threads.js` gives to the `tissadelle-arc` thread. That thread names no `tier`, and `lib/editions.js` lists it on the general tier. None of the source chapters holds a `tier=` block (searched). Nothing is drawn from Season 8 or from any page tagged for the church-space overlay. `lib/locked-pages.json` is empty.

**What a reader of Season 1 may be told.** The page's `revealed_by` is S01E01C01, so its `description` shows under that chapter in *From the Archive*. The `description` and the `plain:` line hold what S01E01C01 and S01E01C04 show (the seal, the hatch, the two clocks, the watch and its log) and, from later chapters, only the gallery as a place. Neither names 2831, a person or an event. The body is open, as every Archive page is. It gives the loss of 2831 one paragraph and two sentences on the accounts, in the words `threshold-station.md` and the timeline entry already use, and it carries nothing of Seasons 6, 7 and 15 beyond the gallery's work order, the approach and the dock's calls to the boundary desk.

Searched and found empty: a count of the station's docks; a number for any dock but the seventh; the dock's size or material; what berths at it; who hung the chronometers; which of C-7A and C-7B is which; a name for the supervising Principal, for the cadets after Shepherd, for the section's other Leads, for Dock Seven's Starwarden or for the night hand; the length of a watch on the dock after 2815; how the gallery is entered; what became of Hale's work order.

## What each statement on the page rests on

In page order. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| A watch log has one line for the time, and Dock Seven keeps two | S01E01C04, Shepherd's block: *"Dock Seven kept two times, and the watch log had one line for it."* **Chosen** as the opening line, reworded |
| The furthest dock out; one of the outer docks; others inboard of it | S01E01C01 (*"Dock Seven was the furthest point out"*); S06E04C01 (*"the furthest out"*); S03E01C05 (*"Dock Seven and the docks inboard of it"*, *"an inboard dock"*); `lib/season-backs/s05.md` and `s06.md` |
| The docks stand out on the water | S01E00C10, as `sceir-light.md` quotes it |
| The walk along the harbour wall; *low and long*; the gallery lit along its seaward side | S06E04C01, Hale's block; S06E06C01, Wender's block; S07E07C02 |
| Nine legs out and nine back; the fourth leg; *They always have*; each instrument sound alone; a pilot flies the water | S06E06C01, Wender's block and the report in it. **Chosen** to give it in the Archive's voice |
| Arrivals through the pressure seal; the cycle at 9.6 seconds | S01E01C01, Galahad's block and Rook-7's log, item 6 |
| The hatch in the same wall, to the right of the seal as the watch desk faces them | **Chosen** (derived). S01E01C04: *"the two chronometers on the wall opposite"*, one above the seal and one above the hatch; the left-hand is the station's (its third `canon_facts` line) and the station's is above the seal (S01E01C01) |
| The station's people come on through the hatch, and a stair takes them up | S03E02C02 (*"before Shepherd was through the hatch"*, *"gone up the stair"*); S01E01C04 (*"Then she went up"*). **Chosen** as a gathered wording |
| A window; a watch desk with a sill | S01E01C01, Syra's block (*"the dock window"*); S01E01C04 (*"the sill of the watch desk"*) |
| Ozone and old metal; Threshold Stink; *Not a hazard. Is an indicator.*; panel 7-C | S01E01C01, Galahad's block and Rook-7's log, items 1 and 5; S03E01C05 |
| Left-hand above the seal, station time; the windows stated in it, the roster kept in it | S01E01C04, the Principal and the third `canon_facts` line; S01E01C01 |
| Right-hand above the hatch, the repeater of Lúnasa's standard, forty seconds later | `threshold-station.md`; `lunasa.md`; S01E01C01; S01E04C01, scene 3 |
| *the station's and the other one* | S01E01C04, Shepherd's block |
| Incident Report 001: Day 47, Halvard, units C-7A and C-7B, Day 12, recalibrated and cleared | `incident-report-001.md` |
| Day 49, the night rotation, 03:10; Day 52, closed as a calibration issue | `maintenance-log-day-49-dock-seven.md`; the administrative response in `incident-report-001.md` |
| The right-hand instrument recalibrated at irregular intervals, a further entry within forty-eight hours of each | S01E01C04, Rook-7's log, source 2 |
| They disagree about when and agree about how long | S01E01C01, Rook-7's log, item 6, given as that log's |
| The gap moves a second or two either side of forty | S01E01C04 and S01E04C01, Rook-7's logs: 38 to 42 |
| The wall keeps no line of what the gap was | `src/glossary/instrument-drift.md`, the last sentence of *Example* (ruled 20 November 2026) |
| C-7A reads forty seconds ahead of C-7B in two filings of 2815; no filing says which is over which door | The Day 49 log (*03:10:41* and *03:10:01*) and the Day 52 addendum (*"+00:40 relative to C-7B"*). **Chosen** to state it and to mark the rest absent. See seam 3 |
| The log on the sill; a cadet writes and initials each line; *Time*, then the state of the seal | S01E01C04; S03E01C05; S03E02C02 |
| *a book kept for the state of a pressure seal* | S01E01C04, Rook-7's log |
| Station time, left-hand; the right-hand outside the log by standing practice | S01E01C04, third `canon_facts` line |
| The Principal's two sentences; the cadet's two | S01E01C04, quoted exactly. **Chosen** to quote both |
| Both readings since her first watch that summer, a stroke between | S01E01C04, prose and first two `canon_facts` lines |
| The condition; the forty-first watch; the night the survey arrived; forty lines initialled | S01E01C04, prose and description |
| One hundred and three watches; late autumn 2826; 38 to 42; twenty-nine at 41 or more; the survey's series from her forty-first watch, the same range | S01E04C01, Rook-7's log and fourth `canon_facts` line |
| The only continuous record of both instruments before the survey's own; borrowed twice through the Principal; she was not told | S01E01C04, third `canon_facts` line and Rook-7's log; S01E04C01 |
| The cadet who followed; *The form was explained...* | S01E04C01, Rook-7's log, quoted exactly |
| One reading in the summer and early autumn of 2828, still forty seconds on | S03E01C05 and S03E02C02, `canon_facts` |
| Soln, 00:00 to 04:00, the Operations Desk; both clocks called aloud; the delay; Traffic Control | `dock-seven-night-watch-addendum-day-52.md`; `src/characters/mera-soln.md` |
| A cadet under a Principal, *not present, and entirely responsible*; twice a week; the log read standing | S01E01C04, Shepherd's block |
| The section: the outer docks, Dock Seven and the docks inboard; what its Lead answers for; the readings the boundary desk's | S03E01C05, Arashobal, and its first two `canon_facts` lines |
| A Lead until the spring of 2828, then its Principals; Shepherd for one summer; the senior Principal; a Lead by autumn 2829 | S03E01C05; S03E02C02, first and third `canon_facts` lines; S03E03C01 (*"with a Lead's initial under the cadet's"*) |
| The log goes up at the turn of the station day | S03E02C02; S03E03C01 |
| Ifor Pask, cargo handling, outer docks | S06E04C01, Rook-7's log and fifth `canon_facts` line |
| *Dock Seven, night hand*; a dock office and the maintenance returns | S07E04C01; S15E01C01 |
| The gallery: seaward side, forty paces, one bench, the viewport, no instruments; the panel at the near end; the ducts end at the bench; not built for two | S06E04C01 |
| The thin water; tapers; classed, and not alive; a hazard; a drift has killed people | `threshold-station.md`; S05E06C03, Shepherd's block and sixth `canon_facts` line |
| The aperture; four months; the Last Stand; the Starwarden by relay; nine at the glass, 0549; evacuation, survival, the vessel, the position logged | S05E06C03, prose and first `canon_facts` line; the timeline entry |
| Three accounts that cannot be reconciled, none adjudicated; the incident file, and two by other hands beside it | The timeline entry *The Last Stand off Dock Seven*; `sufficient-cause.md`. See seam 13 |
| The approach shut that morning; the sixtieth day; the two papers; four lines and forty-three names; the crews' sentence | S06E06C01, first two `canon_facts` lines and Arashobal's block |
| Each paper read as saying what Dock Seven was | S06E06C01, Arashobal's block. **Chosen** to give it as her reading |
| The office held no view; still shut in the deep winter of 2832 | S06E06C01; S07E07C02 |
| The gallery reported warm; four closures within nine days; valve, sensor, rebalance | S06E04C01, first `canon_facts` line; `src/characters/dorrit-hale.md` |
| Hale's test and her walk; thirty, thirty-six, thirty-seven paces; the glass; the film; the two thermometers | S06E04C01, scene 1 |
| Eight causes; the part-number line; her entry; the section lead; the tag; four readings | S06E04C01, scene 3, the entry quoted exactly |
| Pask on thirty-one of fifty-seven days, a pace inside the warm; *I don't know*; Rook-7 at the glass | S06E04C01, scene 2 |
| Spring 2832: ten past three, *on the inner bulkhead now*, the panel still tagged, seven changes, what the desk could say | S07E04C01, scene 1 and fourth `canon_facts` line |
| A later year: nine changes, then nothing; no order; the night hand's account; logged as warm | S15E01C01, scene 1 and second `canon_facts` line |
| The *Dock Seven monitoring station* and its shared shelf | `src/codex/the-short-stair.md`, `location:` and its closing annotation |

## Kept clear of

- **What answered.** Not named, not described, not hinted. The witnesses' word is not on the page. The three accounts are named by their documents and linked, and nothing is said of what any of them holds. Pask's two questions and his word stay in their chapters.
- **The forty seconds.** Not explained or moved. No span of years is computed on the page.
- **What came after the loss.** The signal at the failure point, the arrays' column, the account sent, the funeral, the standing order, and the closing of the file in a later year (S15E05C01 and S15E06C01) are not on the page. The boundary desk's line appears once, as what the desk could tell the dock.
- **Shepherd.** One clause, in the canon fact's words. Nothing of her state after that morning.
- **Viewpoint judgements.** Arashobal's *thin* for the outer docks, the section's *grieving* for Rook-7, Rook-7's withheld assessment, Hale's opinion of the fourth technician and Shepherd's *it had not moved* stay in their blocks.
- **The clocks' form.** Nothing in the body. The borrowed picture's alt is the one its other pages carry.
- **The coast.** Not named and not placed.
- **The station's complement.** No figure but the forty-three names, which is the chapter's own.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery opened. No other writer or work is named.

## Marked absent on the page

Of the dock: its size and material; the count of docks and whether the furthest is the seventh of seven; what berths at it; whether the approach has been reopened; where the window looks; where the stair goes; how the gallery is entered; what the *Dock Seven monitoring station* is; what became of panel 7-C. Of the chronometers: which is C-7A; who hung them and when; whether both clocks are still called aloud at a docking. Of the watch: the Principal's name; the later cadets' names; the Leads before and after Shepherd; the name of Dock Seven's Starwarden and whether that officer is the station's own; how the Operations Desk of 2815 stands to the general operations department; how many watches there are in a station day. Of the crews: the night hand's name; the other eight; how the crews stand to the watch. Of the gallery: whether its exchanger is the one behind the inner bulkhead; what became of Hale's order; whether the far end is warm at the record's latest date. And what produces the forty seconds.

Not stated and not marked: who holds the general operations department after the late spring of 2831 (S05E00C02); the name of Hale's section lead; what the bench is made of.

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first eleven say something about the world, each in the Archive's voice from the record's own words; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| The opening line | *A watch log has one line for the time, and Dock Seven keeps two* | Shepherd's sentence from S01E01C04, turned round and put in the present |
| Seal left, hatch right | *to the right of the seal as the watch desk faces them* | Derived from three statements that agree. See seam 5 |
| The hatch and the stair | *The station's own people come onto the dock through the hatch, and a stair takes them up again* | Two passages of S03E02C02 and one of S01E01C04 |
| The approach | Wender's account of leg four, in the Archive's voice | It is a pilot department's standing knowledge in her block (*"the department had failed good candidates for trusting the wrong one"*). No cause is given |
| C-7A and C-7B | The page says which unit reads ahead in two filings, and marks absent which hangs over which door | It does not join the two. See seam 3 |
| *Three things about the pair* | When and how long, the range, and the wall keeping no line | The first is Rook-7's provisional entry and is given as its log's |
| Both speakers quoted | The Principal's reason and the cadet's answer, each in two sentences | The exchange is the dock's own account of its log, argued on the merits by both |
| The witnesses' word left off | Nine statements at 0549, and no word of what they said | The word is published. The page leaves it to the linked entry. If he would rather it stood here, one clause restores it: *and all nine used the word dragons* |
| The three accounts | Named by document, as the timeline entry names them, with nothing of their contents | See seam 13 |
| Arashobal's reading | *read each paper as written to say what Dock Seven was* | Hers, and given as hers |
| The warm end | The work order in full, then four sentences for 2832 and the later year | It is the gallery's own matter. The page says only what the dock did and what the desk could tell it |
| Title | *Dock Seven* | As the chapters and every page have it |
| Category and place fields | *Locations*; `galaxy: "Milky Way"`, `system: "Sol System"` | As Threshold Station, Lúnasa and the Sceir Light |
| `locationType` | *Dock* | A new value |
| `era` | *recent* | The first report is 2815 UCSD and the station was built about 2813 |
| `known` and `known_note` | *learned*; the name widely known since 2831, the log and the gallery known to the station's people | From the line's notice, the newsnets on `threshold-station.md` and `sufficient-cause.md`'s note. Under 240 characters |
| `revealed_by` | `s01e01c01` | The first chapter in story order whose prose names the dock (no chapter of Season 0 or of S01E00 names it; searched). No `revised_by`: the page is new |
| `description` and `plain` | The place, the pair, the log and the gallery, with no person, year or event | They show under S01E01C01 |
| Tags | `dock-seven`, `threshold-station`, `threshold`, `instrument-drift`, `timekeeping`, `general-operations`, `survey-corps`, `star-rangers`, `sol-system`, `locations` | Lúnasa's set, with `general-operations` added. No thread tag, no tier gate, no `levril` |
| The picture | `lore/boundary-zones-dock-seven.jpg`, with the alt its five other pages carry | It is the filed picture of this wall. See *Owed* and seam 20 |
| The order of the page | The way in, the pair, the log, the watch, the gallery, the thin water, the warm end, what is not held | Place first, then people, then the two dated matters in their order |
| Links added to six pages | One sentence and one list line on `threshold-station.md`; one *See also* entry each on `lunasa.md`, `sceir-light.md` and the pages of Dorrit Hale, Mera Soln and Pren Halvard | Each is an extension. Nothing else on those pages is touched |
| Tense | The place in the present; dated events in the past | |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |

## Figures, for Opus to check

No figure is new. Each is copied, and each sum is shown.

1. **Forty seconds.** S01E01C01: 06:42:17 and 06:42:57, and 57 − 17 = 40. Day 49 log: 03:10:41 and 03:10:01, and 41 − 1 = 40. The picture's digits are the Day 49 pair.
2. **The age of the discrepancy.** First filed 2815 UCSD. 2826 − 2815 = 11. 2828 − 2815 = 13 (S03E01C05 and S03E02C02, *"Thirteen years the station had carried it"*). 2831 − 2815 = 16. The page prints the years and none of the three spans.
3. **Late Summer 2815.** Calibrated Day 12; noticed Day 44 (not on the page); filed Day 47; back on Day 49, and 49 − 47 = 2 days, which is inside forty-eight hours; closed Day 52, and 52 − 47 = 5.
4. **9.6 seconds**, by each instrument: S01E01C01, item 6.
5. **38 to 42 seconds.** 40 − 38 = 2 and 42 − 40 = 2, which is the page's *a second or two either side of forty*.
6. **The watches.** Her first night is watch 1. On the arrival night it is *"forty watches ago"*, so that night is watch 41. The Principal initials one line and *"the thirty-nine before it"*: 1 + 39 = 40 lines, the forty already written. Rook-7's seventh day: 41 + 6 = 47 watches. The survey's logging *"began forty watches after the cadet's"*, which is her forty-first. The whole series: 103. At 41 or above: 29 of 103.
7. **Borrowed twice:** the seventh day (S01E01C04) and the mid-winter review (S01E04C01).
8. **00:00 to 04:00**, and the reading at 01:22 (not on the page): the Day 52 addendum.
9. **The section.** A Lead until the spring of 2828; Shepherd from the early summer to the early autumn of 2828, which is the *one summer* of S03E02C02; a Lead's initial again in the autumn of 2829 (S03E03C01).
10. **The gallery:** forty paces, one bench. Hale's entry has the warmth over the *"last four paces or so"*, and 40 − 36 = 4.
11. **The work order.** Closed four times; first closed on the twenty-first day; the fifty-seventh day is Hale's, and 57 − 21 = 36, the chapter's *"thirty-six days"* (not on the page). The exchanger test took an hour and ten minutes from 1005, which ends at 1115; her readings are at 1118 and 1141, and the attendance ends at 1150. The four readings are 1.5, 1.2, 1.4 and 1.3, no two alike. Eight causes. Thirty-one of fifty-seven days.
12. **2831.** Four months; nine at the glass; 0549; the sixtieth day; four lines and forty-three names.
13. **The exchanger behind the bulkhead.** Seven changes by the spring of 2832 (S07E04C01); nine in all (S15E01C01); 9 − 7 = 2 more after that call.
14. **Quotations checked by script, character for character, against their files:** sixteen spans on the page, all found. The script was shown to fail on a planted error first.

## Seams found and not mended

1. **The day the first report closed.** In the Codex the report is filed on Day 47, the gap is back on Day 49, and the manager's note is dated Day 52. `concordant-membranes.md`, Sen's note on the Day 49 log and S06E07C01 speak of a Day 47 closure (ruled 25 November 2026, `open-questions.md`). The timeline entry *First Drift Report* has the closure first, then the recalibration, then the return, and has the return *"logged in the maintenance record as a single line"*, where the Codex extract is a full entry. The page follows the Codex dates.
2. **What was recalibrated.** Incident Report 001 has both units recalibrated to station-standard time. The Day 49 log compares them against a *"station master clock and portable sync module"*. In 2826 the maintenance log records recalibrations of the right-hand instrument only (S01E01C04), and `threshold-station.md` has a recalibration re-derive the repeater's link corrections. If the left-hand instrument keeps the station's own time, how it stands to a station master clock is not said. The page says what each filing says.
3. **Which unit is which.** C-7A reads forty seconds ahead of C-7B in the two filings of 2815 that give a direction. In 2826 the instrument above the hatch reads forty seconds later than the one above the seal. If the gap has always run one way, C-7A is the repeater and C-7B the station's own. No page says so, and the filed picture puts 03:10:01 on the left and 03:10:41 on the right, which agrees. The page does not join them.
4. **Flat, or 38 to 42.** Soln's addendum has *"exactly +00:40"* and no drift across a watch. Rook-7's Codex log has *"same value"* on seven days. `lunasa.md` has *"It does not grow and does not shrink"*, and `threshold-station.md` *"at the same forty seconds"*. Delveyne read every recalibration entry as back to forty, *"Not forty-one"*. Shepherd's block in S03E01C05 has *"it had not moved"*. Her own log runs 38 to 42, with twenty-nine watches of a hundred and three at 41 or more, and the survey's series agrees. `instrument-drift.md` already says *near forty*. The page gives the range and keeps her sentence in its block.
5. **One wall.** The chapters put both chronometers on *"the wall"*, so the seal and the hatch are in one wall, across from the watch desk. The chapter pictures differ: one has a clock high above the seal, one has a bench built into the wall by a pressure door and a window. The page follows the prose.
6. **How often the log is written.** Shepherd writes one time line a watch and stands one watch a night. Rook-7 has the station recording the gap *"twice a night"* (S01E01C04), S01E04C01's description has *"both clocks, twice a night"*, and Rook-7's series is read *"at each watch change"*. Two readings a night, or two entries, are both open. The page says neither.
7. **Who stands the watch.** In 2815 it is a Watch Officer of the Operations Desk, four hours from midnight. From 2826 it is a cadet of the general operations watch under a Principal. `threshold-station.md` lists an Operations Desk among the Codex filings' own names. Whether the two are one chain under two names is not said. Marked absent.
8. **Whose Starwarden.** S05E06C03 and `sufficient-cause.md` have *"Dock Seven's"* Starwarden join the Triumvirate. `threshold-station.md` has a Starwarden answer for the station. Marked absent.
9. **The complement.** Forty-seven (S01E01C01), nine hundred (S05E06C03), forty-three names from the outer docks alone (S06E06C01). `threshold-station.md` already says the Archive does not reconcile the figures.
10. **One exchanger or two.** The gallery's panel is at its near end, and by the fifty-seventh day it had a valve, a sensor and a rebalance from the Maintenance Division's technicians (S06E04C01). In the spring of 2832 the night hand says *"We've changed that exchanger seven times"* and that the panel is still tagged (S07E04C01). S15E01C01 has nine changes for *"the exchanger behind the inner bulkhead"*, by the dock's night crew. Whether that is the gallery's plant, and whether the seven count anything from the four closures, is not said. Hale's page says the record does not hold what became of her order. Marked absent.
11. **Where the warmth is.** At the far end of the gallery in the autumn of 2831; *"on the inner bulkhead now"* in the spring of 2832; and in two chapters' `canon_facts`, *"the warmth at the failure point"*, which is a position on the water that the approach lane passes at four kilometres. The page keeps the dock's reading and the desk's reading as two things, as the night hand's question does.
12. **Distances.** The hull stops at forty kilometres and reports the aperture at forty; the Guild's file has the couriers at *"a position forty kilometres off Dock Seven"*; the hull comes inside twenty; the lane passes the logged position at four; and nine people watch through a viewport. The page gives no distance.
13. **Which three accounts.** The timeline entry and `threshold-station.md` have the incident file with two accounts beside it, the Guild's and the Institute's. `hyperfold-yield-combine.md` lists the Institute's, the witness record and the Survey Archive's own. Sen's note on the material account files it next to the Guild's paper and a chaplaincy working paper, which makes three papers beside the file. The page follows the timeline entry.
14. **Two generations of handbooks.** S05E06C03 gives Threshold's boundary handbooks two generations, at a station eighteen years old in 2831. The page says *handbooks* and no count.
15. **The monitoring station.** *The Short Stair* is a shared-shelf copy *"from the Dock Seven monitoring station"*. No chapter has a monitoring station on the dock. Marked absent.
16. **Report numbers.** S01E01C02 has *Report 7 (Year 3)*, *Report 14 (Year 5)* and *Report 22 (Year 8)* beside *"three incident reports"* and the Codex's Incident Report 001. It is the standing exception. The page uses none of them.
17. **Thin.** Arashobal has the outer docks *"thin"* since the hour she first stood on them (S03E01C05), and *"thin for three years"* in 2831 (S05E00C02). The first reads as the boundary and the second as the roster. Not on the page.
18. **The order of Day 52.** Soln's watch is the first four hours of Day 52, and her addendum is *"filed after"* the manager's note of the same day. Both can stand. The page gives the day and no order.
19. **Callouts.** In 2815 every handoff is confirmed on two clocks. In 2826 the Principal says the station has one time and the windows are stated in it. Whether the callouts lapsed is not said. Marked absent.
20. **The borrowed picture.** It shows a dark counter with a closed brown book, where the prose has a watch desk with a sill and the chapter pictures show a log of thin grey leaves. Its digits are the Day 49 pair of 2815. Its alt says *atomic clock*, which no page's body says of the pair.
21. **Reading the pair.** Delveyne's objection is that a watch-stander reads *"two wall faces in turn"*, and that turning the head takes about a second. `threshold-station.md` has a watch officer read both *"at a glance"*. *Faces* is also Syra's word in S01E01C01, against readouts with no dial.
22. **Halvard's later filings.** `threshold-station.md` has the reporting officer keep filing after the closure. The record holds no second filing in Halvard's name, as Halvard's own page says. The page calls the report the first on the pair and says no more.
23. **The name as a link.** Where other pages make *Dock Seven* a link, they mean the event: ten links go to S05E06C03 (*"loss at Dock Seven"* and the like), and four on `levrils.md`, `fold-transit-catastrophic-failure.md` and the Kept Line's page go to the Combine's page. Those are right as they stand, and none is re-pointed. The dock as a place is named in plain text almost everywhere.
24. **The Dock Seven of the kept hill.** S06E03C01's `location:` has *"a Dock Seven reached from them"*. What is found there is that chapter's, as `sufficient-cause.md` says of its bridge, and nothing of it is entered as a fact about the dock.

## The two critic passes

- **From the reader's seat** (the `benevolent-critic` first pass, run by the drafter). The page closes nothing the chapters leave open and offers no familiar thing as reassurance. Its last dated matter ends on a dock that logs a warmth as warm, and its last line marks the forty seconds absent. Debts: none new.
- **Line by line** (the `style-critic` scan against `src/lore/*.md`). No dash, no denial-then-assertion pair, no hedged simile. Sentence length is under the lore baseline (median 14 words against 17). One *as though* is the crews' own. *Eleven* does not appear. Two repetitions were varied (the range, and *ten past three*).

## Owed

- **A picture of its own, if he wants one.** The page borrows the filed picture of the wall, which five other pages already show. A picture of the outer gallery, or of the dock from the water, would be Opus's. `chapters/s06e01c02.jpg` and `chapters/s06e04c01.jpg` are the gallery, and `chapters/s01e01c04.jpg` is the watch desk. No picture is generated and no prompt is written here.
- **More links to the page, if wanted.** Six pages link it now. The plain-text mentions of the dock as a place (the pages of Shepherd, Delveyne and Rook-7, `instrument-drift.md`, `general-operations.md`) could each take a link. That is a mechanical edit to published pages, left for Opus.
- **The chapters' `related:` lists** do not name the page, since no chapter is edited. *From the Archive* will show it under S01E01C01 through `revealed_by`.
- **`lib/season-backs/s06.md`** has a line for Dock Seven. It is plain text and is not changed.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/dock-seven.md` (new).
- `src/lore/threshold-station.md`, `src/lore/lunasa.md`, `src/lore/sceir-light.md`, `src/characters/dorrit-hale.md`, `src/characters/mera-soln.md`, `src/characters/pren-halvard.md` (one link each; Threshold Station two).
- `story-bible/intake-2026-12-30-dock-seven.md` (this note).
- `changelog.d/2026-12-30-dock-seven.md`.
