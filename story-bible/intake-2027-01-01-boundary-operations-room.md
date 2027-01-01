# Intake, 1 January 2027: the Boundary Operations Room at Threshold Station, a location page

Nothing here waits on him, so `open-questions.md` gains no entry. Three choices he may want to make are set out near the end, each with a recommendation that stands meanwhile. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and the pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/boundary-operations-room.md`, titled *Boundary Operations Room*: the room at Threshold Station that runs the boundary monitoring, with its operations table, the boundary desk inside it, the desk's shift sheet, its watch log and its drift log, and the people the chapters put at the desk. The room is in the `location:` line of two chapters (S01E02C03, S03E02C01) and is named in the prose of three more (S07E04C01, S07E06C01, S15E01C01). The boundary desk is the `location:` of three (S07E04C01, S07E07C01, S15E01C01), and of two more in part (S07E06C01, S15E06C01). Until now the room had one sentence on the Threshold Station page: *"A Boundary Operations Room runs the monitoring; a boundary desk sits inside it"*. The desk's Dock Seven line is told on the pages of Syra, Toval and Rook-7 as those three people's matter. No page gave the room, the sheet or the two logs as things.

**It designs nothing.** It invents no person, name, rank, date, figure, instrument, custom or mechanism. Where it says in the Archive's voice something a chapter gives in one character's block, the statement is listed below as chosen. No chapter, Codex entry or `canon_facts` line is edited, and no engine file. Four published pages gain one link each, on words already there. It borrows one filed picture, looked at before it was chosen, with new alt text. No image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from the coordinating session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a fill choice under that direction, made by the session that briefed the draft. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what the record already tells.

## Confirmed before drafting

- **There is enough for a page.** The brief asked for this check first. Beyond the one sentence on `threshold-station.md`, the chapters give the room a door, a stair, a walk of nine minutes and a table with a display, and they give the desk a sheet of forty-one lines with a rule of order, an annual audit, a mark for the margin, a watch log with a stated form and a drift log with a stated form and a quarterly review. None of that is on any lore page.
- **No page for it on `origin/main`** at `7faa05e1`. No file under `src/` has *boundary-operations* or *boundary-desk* in its name, and no lore, glossary or Codex page carries the title.
- **The rulings that touch it.** `open-questions.md` has one: *A bridge for Syra taking the boundary desk*, **RULED: leave as a marked absence**. The page marks it absent. `images.md` records the boundary desk's form in two pictures as a guess (*"The boundary desk has a form (a slate slab under the Operations Room's window, four sealed housings, one low drawer)"*, and *"The certified instruments as plain sealed housings is the largest guess in the pass"*), and the room itself as *Guessed* under `s01e02c03.jpg`. So nothing in the body of the page rests on a picture.
- **Only Threshold has one.** A search of `src/` for *Boundary Operations*, *operations room* and *operations table* found the room at Threshold alone. *Boundary-operations* with a hyphen is the charter's word for the whole Corps (*"an independent boundary-operations body"*), on seven pages, and is not this room. Ilvane's page has *"the boundary desks of the record"* in the plural and names no second one.
- `lib/locked-pages.json` is empty, so none of the four pages that gain a link is locked.

## The rulings the page was written to

These are his, recorded elsewhere, and are not relabelled here.

- **Season 1's open answers stay open** (the brief, and `threshold-station.md`, *What Is Not Established*). The page says nothing on why clocks or readings disagree, on what is beyond the boundary, or on whether anyone was wrong. It names the forty seconds once, as a thing the station's page holds.
- **Syra's taking of the desk is a marked absence** (`open-questions.md`, above).
- **What answered at Dock Seven stays off the pages** (11 December 2026, as `intake-2026-12-30-dock-seven.md` records it). The page links the timeline entry for that morning and says nothing of it beyond who was on the desk and that the desk was asked for.
- **Nothing acquires a repeatable answer, and a Membrane Shadow is never explained** (30 October 2026, and the brief). The Gravimetry Desk is named once, in the list of absences, and its casebook is not mentioned.
- **Dates are absolute.** Every date on the page is a year UCSD with the chapter's season, or *a later year, which the record does not number*, in the chapters' own words.
- **The record ranks no character, and no generic prefix.** Officers are given by rank and name or by rank alone.
- **Made objects are matte and unlit** (the 29th-century look). The body describes no instrument. The borrowed picture shows one small light on each housing, and its alt text says so. See seam 8.

## What was read

In full: `CLAUDE.md` (the sections on authority, which model does which work, and all of *Content authoring conventions*); the `narrative-prose` skill; S01E02C03, S03E02C01, S07E04C01, S07E06C01, S07E07C01 and S15E01C01, prose and `canon_facts`; Syra's scene of S15E06C01 and its `canon_facts`; `src/lore/threshold-station.md`, `threshold-traffic-control.md` and `dock-seven.md`; the pages of Syra and Toval; `intake-2026-12-30-dock-seven.md` (the form of this note), `intake-2026-12-15-new-material.md`, and `changelog.d/README.md`.

By passage and `canon_facts`, found by search (*boundary desk*, *Boundary Operations*, *operations room*, *operations table*, *room record*, *line nineteen*, *shift sheet*, *drift log*, *arrays' column*, *Dock Seven line*, *Gravimetry Desk* across `src/` and `lib/season-backs`): S01E03C01, S01E04C01, S03E01C05, S05E06C03, S06E03C01, S07E01C01, S07E01C03, S07E03C01, S07E07C02 and S15E02C01; the pages of Rook-7, Cael, Sen, Wyn, Ilvane, Karla Wender and Maren Halloran; `src/lore/sufficient-cause.md`, `quantum-space-harmonics.md`, `krenyi.md`, `star-rangers-command-hierarchy.md`, `star-rangers-academy.md` and `survey-corps-standards-office.md`; `src/glossary/general-operations.md` and `record-leaf.md`; `src/codex/rook-7-first-week-log.md` and `survey-corps-protocol.md`; `intake-2026-12-31-traffic-control.md`; `open-questions.md` and `images.md` at every line with *Boundary Operations* or *boundary desk*.

The pictures `chapters/s01e02c03.jpg`, `chapters/s07e04c01.jpg` and `chapters/s15e01c01.jpg` were looked at.

**The tier of each source.** Every chapter drawn on is in Seasons 1, 3, 5, 7 or 15, which `lib/storyline-threads.js` gives to the `tissadelle-arc` thread. That thread names no `tier`. None of the chapters drawn on holds a `tier=` block (searched). Nothing is drawn from a page tagged for the church-space overlay.

**What a reader of Season 1 may be told.** The page's `revealed_by` is S01E02C03, so its `description` shows under that chapter in *From the Archive*. The `description` and the `plain:` line hold the room, the table, the desk, the sheet and the two logs as things. Neither names a person, a year, an event or a reading, and neither names the Dock Seven line. The body is open, as every Archive page is. It gives what Seasons 7 and 15 say of the desk's own books, and it leaves what those seasons are about to their chapters (see *Kept clear of*).

Searched and found empty: the room's place on the station, its size, a window in any chapter's prose; who had the room in 2826 UCSD; when the desk was set up and who held it before Syra; the name of any human Officer on its watches; what any line but the nineteenth reads; which two lines were struck; when the sheet or either log was begun; what the room record is.

## What each statement on the page rests on

In page order. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| The desk takes its sheet from line one, in order, at every change of shift | S07E06C01, Toval's block (*"He began at line one. The sheet was taken in order."*); S15E01C01 (*"She began at line one."*). **Chosen** as the opening line |
| The room runs the station's boundary monitoring; the boundary desk is inside it | `threshold-station.md`, *What the Station Holds* |
| The desk is the Survey Corps detachment's | `threshold-station.md`, *Who Is Here* (*"The Survey Corps detachment holds the boundary desk"*) |
| No plan of the station is published | `threshold-station.md` (*"no plan is published"*) |
| Up from the docks; the stair with a turn in it | S15E01C01 (*"came up to the boundary desk in person"*, *"He went down. Toval heard him as far as the turn of the stair."*). **Chosen** as a gathered wording |
| The assembly hall above, nine minutes' walk by Rook-7's count | S07E06C01, Rook-7's log (*"Walking time from this hall to the Boundary Operations Room: nine minutes"*), Toval's block (*"Somewhere above him"*) and Rook-7's log again (*"She had come down to the desk at 1510"*) |
| The long gallery, and the water off Dock Seven seen from it | S07E06C01, Toval's block |
| The desk's papers go up to the High Captain's office | S07E04C01 (*"She would go up before the week was out"*); S07E07C02 (*"the boundary desk's audit, which had come up that day"*, *"The sheet came up at the end of the shift"*). Given as the chapters' word, since it may be a word of rank and not of stairs |
| The door; the dock hand standing at it | S15E01C01, first sentence |
| The small sounds | S07E04C01, Toval's block, quoted |
| Late autumn 2826, before dawn; the operations table; Thorne at it, Elvira near the wall; three traces; Syra's three circles | S01E02C03, timestamp, Galahad's block and Syra's block |
| The advisory decided at the table | S01E02C03, Galahad's block; S01E04C01 (*"He had known that at the operations table with the traces still up."*) |
| The room record | S01E02C03, Rook-7's log, quoted. **Chosen** to say on the strength of one line that the room has a record |
| The transit briefing of summer 2828: forty minutes, a Starwarden presiding, the readings put up, Shepherd stating the window, the Chief Pilot at the end of the table | S03E02C01, `location:`, Shepherd's block and the first `canon_facts` line |
| Arashobal's two sentences, and her reason | S03E01C05, quoted |
| Certified instruments, some called gauges; the low drawer under them; the shelf of filled logs; Rook-7 at the end of the desk, a hand flat on the wall | S07E04C01, S07E07C01, S15E01C01 and S15E06C01. **Chosen** to join *certified instruments* and *certified gauges* in one sentence |
| The desk can be rung from the docks and asked for from a hull | S07E04C01 (*"The dock crew rang the boundary desk"*); S05E06C03 |
| *Threshold. Boundary desk, not the duty officer.*; the desk was Syra and Toval; her instruction | S05E06C03, Shepherd's block and Syra's block, quoted |
| The desk listened on the relay | S05E06C03 (*"joining by relay with the boundary desk listening and the log running"*) |
| The sheet is a list of lines, each a reading to be taken | S07E04C01 (*"Forty lines taken and entered"*); S07E07C01. **Chosen** as a gathered wording |
| Forty-one lines in 2832 | S07E06C01 (twice); S07E07C01; S07E07C02 |
| Taken at each change of shift; three in a station day, at 0600, 1400 and 2200 | S07E04C01 (2200, and *"the six o'clock reading"*); S07E06C01 (*"The afternoon watch begins at 1400"*); S15E01C01 and S15E06C01 (*"I'll take it at six"*, *"I'll take it at ten"*). **Chosen**: no chapter lists the three in one place |
| The handover: the sheet and the state of two gauges | S15E01C01, Toval's block, quoted |
| The reason for the order | S07E06C01, Toval's block, Syra's answer as he reports it, quoted |
| No column for a remark; one small mark in the margin, for a thing to be raised aloud at the end of the shift | S07E04C01, Toval's block; S07E07C01, Rook-7's log |
| Once taken, the sheet is filed; through 2832 it reached the High Captain every day | S07E04C01 (*"with the sheet filed"*); S07E06C01 (*"receiving the sheet"*); S07E07C02 (*"as it had every day for a year"*). See seam 5 |
| The audit: once a year, in the deep winter, when the thin water is quiet; every line says what it is for, or is struck; the reason | S07E07C01, Syra's block, the reason quoted |
| The test | S07E07C01, Toval (*"No decision on this desk in a year has depended on line nineteen... That's the test you gave me for the other forty."*). **Chosen** to put it in one sentence |
| The audit of 2832 was the Cadet's: thirty-eight kept, two struck, one flagged; it went up | S07E07C01; S07E07C02 |
| Line nineteen is the Dock Seven line; *Dock Seven, failure point, each shift.* | S07E07C01, quoted |
| It reads the failure point off Dock Seven, the position the station logged in the mid-autumn of 2831 | S15E01C01, Toval's block; `dock-seven.md` and `threshold-station.md` (*"logged Line Captain Shepherd's position at the failure point"*). **Chosen** to join the two without the officer's name |
| Put on the sheet in the deep winter of 2831, the morning after the account was sent; no order; nothing beside it | S07E07C01, prose and second `canon_facts` line; S07E07C02 (the account *"sent at 0610, Deep Winter, 2831"*) |
| Two columns; the figure and its band; the arrays nobody has been able to certify; the assumption at the column's head, in the Senior Archivist's wording | S07E04C01; S15E01C01; S07E07C01, Rook-7's log; S07E03C01, third `canon_facts` line |
| Rook-7 gives the column aloud when the reader reaches the line | S07E06C01; S15E01C01 (*"It did not speak until she reached the line."*) |
| The same four phrases through 2832, and still in the later year | S07E04C01, S07E06C01, S07E07C01 (*"on the first day, and on every shift between"*), S15E01C01, the phrases quoted |
| Taken when the sheet is taken, and not between | S07E04C01; S15E01C01, Syra (*"The line is taken when the sheet is taken."*) |
| Two readers turn about from the spring of 2832 | S07E04C01, first `canon_facts` line |
| *use: none shown*; the Analyst's name against the decision; both went up | S07E07C01; S07E07C02, quoted |
| The standing order's first clause, and the line for the sheet | S07E07C02, quoted, and its second `canon_facts` line |
| Hers to strike, and not the desk's | S07E07C02, Wender's block (*"anyone who wanted it struck would have to come and say so to her"*); S15E06C01, Syra (*"It has not been the desk's line since the High Captain wrote it into standing orders."*). **Chosen** as a gathered wording |
| The watch log's form; a visit in the same form as a call; the line for a query | S15E01C01, Toval's block |
| The calls from Dock Seven's night hand | S07E04C01; S15E01C01; `dock-seven.md` |
| *The desk reads the failure point. It doesn't read your bulkhead.* | S07E04C01, Toval, quoted |
| The slip; the second column not copied, and why; the entry's three phrases | S15E01C01, quoted |
| No place for a question that has stopped coming; Toval's sentence | S15E01C01, Toval's block, quoted. Given as his |
| The drift log: the low drawer, a plain book, the schedule inside its cover, the five things an entry gives, the gauges in it many times | S07E04C01; S15E01C01 |
| What the desk does with a lean | S07E04C01, Syra's block, quoted. Given as the chapter's |
| The quarter; closed against new figures or carried with the date; most closed within the year; *Carried* | S15E01C01, Syra's block and fourth `canon_facts` line |
| The gauge that leans low in cold weather | S15E01C01, Syra's block |
| No person in the book before the spring of 2832; Syra's entry for herself; the oldest open entry | S07E04C01; S15E01C01 |
| The survey used the room in 2826; the readings the desk's by the early summer of 2828; Syra and Toval by the mid-autumn of 2831; when she took it not on record | S01E02C03; S03E01C05; S05E06C03; `syra.md` |
| The two Officers | S15E01C01 (*"a human Officer of the day watch"*); S07E06C01 (*"a human Officer who had volunteered to hold the desk through the service"*, *"He took the desk at 1358"*). **Chosen** to say from these that the two Krenyi do not stand every watch |
| Rook-7 is the Constabulary's field analyst | `threshold-station.md`; `rook-7.md` |

## Kept clear of

- **What the Dock Seven line is about.** The page gives the line's place on the sheet, its two columns, its four phrases and the order that holds it. It does not say whose position the failure point is, what the account asked, who might answer, or what a signal on the arrays does. The words *signal*, *answer* and *warm edge* are not on the page.
- **The closing of the file.** S15E05C01 and S15E06C01 are not drawn on for any event. The page does not say that the file closed, that the desk column changed or that the four phrases did. The pages of Syra, Toval and Rook-7 already tell it. S15E06C01 is cited above for one sentence of Syra's about whose line it is.
- **Syra's entry for herself.** One sentence and a link. The direction of the lean, its six added words and what she told the High Captain are on her page and stay there.
- **The funeral.** Named only as *a service in the assembly hall*.
- **The forty seconds, the model and the advisory.** One link each. Nothing of what the three traces showed, and no cause.
- **The Gravimetry Desk and its shadows.** One clause among the absences.
- **Viewpoint judgements.** Toval's wanting the figure to be news, Syra's disappointment, Wender's reasons for the order, Shepherd's counting of rooms and the Chief Pilot's reasons for being in one stay in their blocks.
- **The pictures.** No sentence of the body rests on one. The window, the slate, the colour of the walls and the sealed housings are not in the body.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery opened. No other writer or work is named.

## Marked absent on the page

Of the room: where on the station it is, its size, what else is in it; who works in it besides the desk; whether the operations table and the boundary desk are one piece of furniture or two; what the room record is and who keeps it; how the Gravimetry Desk stands to the room; who had the room in 2826 UCSD. In the body, what the small sounds were. Of the desk: when it was set up and who held it before Syra; how many stand its watches and the name of any Officer; what its instruments are and how many; what the station's duty officer is to it. Of the sheet: what the other forty lines read and which two were struck; when it was first kept; what the mark looks like. Of the logs: when either was begun; what the schedule sets down. Of line nineteen: whether the arrays are reading.

Not stated and not marked: a window (seam 7); the count of entries on the line (seam 4); the hour at which a reader reaches line nineteen (1412, 2214 and 1409 in three chapters); Syra's rank on the desk, which her page gives as *a Section Lead or above*; who gave her the boundary data; the units of a figure, which the chapters call *divisions*.

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first twelve say something about the world, each in the Archive's voice from the record's own words; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| The opening line | *The boundary desk takes its sheet from line one, in order, at every change of shift* | The rule is the chapters'. Opening the page with it is the choice |
| Where it is | *It is up from the docks*; the stair; the hall above; the papers that *go up* | Four passages from two chapters, gathered. The last is given as the chapters' word |
| The room record | *The room, then, has a record of what is said in it* | One line of Rook-7's log. What the record is stays absent |
| *some of them are called gauges* | The certified instruments and the certified gauges, in one sentence | The chapters use both words at the desk and never say that all the instruments are gauges |
| The sheet | *a list of lines, and each line is a reading to be taken* | Gathered. See seam 5 for what the chapters leave unsaid of the sheet as an object |
| Three changes of shift | *at 0600, at 1400 and at 2200, station time* | Gathered from five chapters. The count of entries agrees with three a day (figure 8) |
| The audit's test | *whether any decision in the year depended on the line* | Toval's statement of the test Syra gave him, shortened |
| The failure point | *the position the station logged in the mid-autumn of 2831 UCSD* | Joins S15E01C01 to the Dock Seven page, without the officer |
| *hers to strike, and not the desk's* | The line's standing after the order | Wender's block and Syra's later sentence |
| The closing of the file left off | Nothing of S15E05C01 and S15E06C01 as events | The three character pages tell it. If he would rather the room's page carried it, one sentence restores it: *In a later autumn the Dock Seven file was closed, and the line stayed on the sheet under that order.* |
| *The two of them do not stand every watch* | From the two human Officers | See seam 3 |
| Narration quoted from a viewpoint block | Syra's block twice (the audit's reason, the lean) and Toval's twice (the slip, the log) | Each is given as that block's or that person's, never as the Archive's own |
| Title | *Boundary Operations Room* | As the two `location:` lines and the prose have it. No article, as *Dock Seven* and *Traffic Control* |
| File name | `boundary-operations-room.md`, with no station prefix | The name is found at Threshold alone. Traffic Control took a prefix because other traffic offices exist |
| Category and place fields | *Locations*; `galaxy: "Milky Way"`, `system: "Sol System"` | As Threshold Station and Dock Seven |
| `locationType` | *Room* | A new value |
| `era` | *recent* | The room is first seen in 2826 UCSD |
| `known` and `known_note` | *specialist*; known at the station and in the detachment that holds the desk | Nothing in the record makes the room widely known |
| `revealed_by` | `s01e02c03` | The first chapter in story order whose prose or `location:` names the room (searched). No `revised_by`: the page is new |
| `description` and `plain` | The room, the table, the desk, the sheet and the two logs, with no person, year, event or reading | They show under S01E02C03 |
| Tags | `boundary-operations-room`, `boundary-operations`, `boundary-desk`, `threshold-station`, `threshold`, `boundary`, `dock-seven`, `survey-corps`, `star-rangers`, `sol-system`, `locations` | `boundary-operations` is S03E02C01's own tag. No `instrument-drift`: the drift log's drift is a gauge's lean, and that tag is the forty seconds'. No thread tag, no tier gate |
| The picture | `chapters/s07e04c01.jpg`, with new alt text | It shows the desk, the instruments and the open drawer, which are the page's own things. The alt says what is in the frame, the lights on the housings and the empty drawer included. See seams 7 and 8 |
| The order of the page | Where it is, the table, the desk, the sheet, line nineteen, the watch log, the drift log, who is at the desk, what is not held | Place first, then the desk's three books, then people |
| Links added to four pages | `threshold-station.md` (*Boundary Operations Room*), `dock-seven.md`, `syra.md` and `toval.md` (*boundary desk*) | Each is on words already there. Nothing else on those pages is touched |
| Tense | The room and the desk's practice in the present; dated events in the past | |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |

## Figures, for Opus to check

No figure is new. Each is copied, and each sum is shown.

1. **Forty-one lines.** S07E06C01 (Rook-7's log and Toval's block), S07E07C01 and S07E07C02. The audit: 38 + 2 + 1 = 41. S07E04C01 has *"Forty lines taken and entered"* and then line nineteen: 40 + 1 = 41. The page's *the other forty lines* is 41 − 1.
2. **Three changes of shift.** 2200 (S07E04C01); 0600 (S07E04C01, S15E06C01); 1400 (S07E06C01, S07E07C01, S15E01C01, S15E02C01).
3. **Nine minutes.** They left the hall at 1349, and Toval took the desk at 1358: 1349 + 9 = 1358.
4. **Forty minutes** is the length of the briefing (S03E02C01). The window *"forty minutes narrower than the band"* is another forty, and is not on the page.
5. **The dates.** Late autumn 2826 (S01E02C03); early summer 2828 (S03E01C05); summer 2828 (S03E02C01); mid-autumn 2831 (S05E06C03); deep winter 2831 (the account, S07E07C02); spring 2832 (S07E04C01); mid-autumn 2832 (S07E06C01); deep winter 2832 (S07E07C01 and C02).
6. **The audit** kept thirty-eight, struck two and flagged one.
7. **The drift log.** Five things in an entry: the instrument, the date found, the direction, the magnitude, how it was detected. Each quarter. Three gauges were due on the night of S15E01C01, two closed and one carried; only the carried one is on the page.
8. **The count of entries**, which is not on the page: *"a thousand and ninety-some"* (Toval), one thousand and ninety-six (Rook-7 and Cael). Three a day for 365 days is 1,095, and the entry at 1400 on the day of the audit makes 1,096. See seam 4.
9. **Quotations checked by script, character for character, against their files:** twenty-five spans on the page, one of them against two chapters, all found. The script also fails if the page holds an italic run or a block quotation that is not on its list, and it was shown to fail on a planted error first.

## Seams found and not mended

1. **Forty-one lines, and two struck.** The sheet has forty-one lines in the mid-autumn and the deep winter of 2832 UCSD, and the audit of that deep winter strikes two. In the later year Syra says *"Between times the desk has forty other things on it"* (S15E01C01), which is forty-one again. Lines may have been added, or forty may be a round word. The page gives forty-one for 2832 and no count after it.
2. **Still the nineteenth.** In the later year Syra *"reached nineteen in its order"* (S15E06C01). If two lines were struck and the rest renumbered, the Dock Seven line is nineteenth only if both struck lines came after it. Not on the page.
3. **Who stands the desk's watches.** In 2831 the desk *"was herself and Toval"* (S05E06C03). In 2832 and after, human Officers hold watches on it, and Toval's page has *"the humans on the desk"*. Two readers take line nineteen turn about at three changes a day, so the reader of the line at a change is not always the one who stands the watch after it: in S15E01C01 the 0600 entry is Syra's, and an Officer of the day watch hands Toval the desk at 1400. Whether the Officers are the Survey's is not said. The page says the two do not stand every watch, and marks the rest absent.
4. **The day watch, and a year of entries.** The afternoon watch begins at 1400 (S07E06C01), and an Officer of the day watch hands over at 1400 (S15E01C01). In S07E04C01 Syra reaches for the sheet at *"the end of a day watch"*, and *"The entry at six in the evening would be the entry she had made at two"*, which puts the end of a day watch near six in the evening. It may be the Analyst's own working day. And one thousand and ninety-six entries is three a day for 365 days, and one more; the year from the deep winter of 2831 runs through a February, and the record does not say whether 2832 UCSD had a leap day. The page names no watch's length and prints no count.
5. **What the sheet is as an object.** It is *"taken"* at each change, *"filed"* after it, and *"closed"* before a thing is raised aloud. Line nineteen also shows *"two entries for the day so far, one above the other"* (S07E04C01) and *"the same four going back up the page as far as the page went"* (S07E06C01), and it *"came up at the end of the shift"* to the High Captain *"every day for a year"*. Whether there is a sheet to a shift, a sheet to a day or one running book is not said. The page says it is taken, filed and sent up, and does not say how many sheets that is.
6. **Table or desk.** The prose has an *operations table* with a display (S01E02C03), a table with an end (S03E02C01), and a desk with an end at a wall, instruments on it and a drawer under them (Seasons 7 and 15). No sentence says whether they are one thing. The pictures give both answers: `s07e04c01.jpg` and `s07e07c01.jpg` have the desk as a slab under the window with four housings, and `s15e01c01.jpg` and `s15e06c01.jpg` have the desk's work done at the table in the middle of the room. `images.md` marks the desk's form as a guess. Marked absent.
7. **The window.** Every filed picture of the room has a long window on the sea. No chapter's prose gives the room a window. The page's body neither states one nor marks one absent, and its borrowed picture shows one.
8. **The housings.** The borrowed picture shows four sealed housings, each with a small pale light on its front. The prose has *certified instruments* and *gauges* and no form for either, and the look of the century is matte and unlit. The alt text describes the frame. The body says nothing of what an instrument looks like. The picture also shows the drawer empty, with the book out of it and a second book shut on the desk, and the prose has one drift log.
9. **Whose room it was in 2826.** The survey team worked in it before dawn, and Rook-7's log speaks of a *room record*. `threshold-station.md` has the station with no certified boundary analyst on its establishment for most of eleven years. Who ran the monitoring in the room then, and for whom the room record was kept, are not said. Marked absent.
10. **The whole operations room.** Thorne's block in S01E03C01 has Syra's sentence said *"in front of the whole operations room"*. S01E02C03 puts four people in it. Whether anyone else was there is not said. The page names the four.
11. **The Starwarden of 2828.** S03E02C01 has *"The officer presiding, a Starwarden"*. `threshold-station.md` has a Starwarden answer for the station, with no name. Whether they are one officer is not said, as with Dock Seven's Starwarden of 2831 (`intake-2026-12-30-dock-seven.md`, seam 8). The page says *A Starwarden presided*.
12. **Up and down.** The dock hand comes *up* to the desk and goes *down* by a stair. Syra comes *down* to the desk from the hall. The sheet and the audit go *up* to the High Captain. The walk from the hall passes a *long gallery* with the water off Dock Seven in view, and Dock Seven has an *outer gallery* of its own, which is a different place. No plan joins these. The page gives each in the chapter's word.
13. **The duty officer.** S05E06C03 has *"Boundary desk, not the duty officer"*. No page says what Threshold's duty officer is, or whose. Marked absent.
14. **The desk in 2828.** Arashobal's sentence gives the boundary desk as *"the Survey's own"* in the early summer of 2828. That summer's briefing, in the Boundary Operations Room, is general operations' and is presided over by a Starwarden, and nobody from the boundary desk speaks in it. Who held the desk then is not said. Marked absent, with the rest of the time before Syra.
15. **The monitoring and the Survey Office.** `threshold-station.md` has a Survey Office *"on the east wall, boundary-side"* and, in the next sentence, a Boundary Operations Room that *"runs the monitoring"*. How the office stands to the room is not said, and the page does not raise it.
16. **A tag that is also the Corps' description.** S03E02C01 is tagged `boundary-operations` for this room. On seven lore and timeline pages *boundary-operations* is the charter's phrase for the Star Rangers as a body. The page takes the chapter's tag.

## The two critic passes

- **From the reader's seat** (a read by the drafter on the `benevolent-critic` skill's first-pass questions; the skill itself was not run, and the Opus review is the critic's). The page closes nothing the chapters leave open. It says what the desk writes down and never what a reading means, and its last line leaves the arrays' column resting on an assumption, as the chapters do. It does not use the familiar look of an operations room to reassure: the one thing it says of the room itself is that it makes small sounds nobody has named. Debts: none new.
- **Line by line** (the `style-critic` skill, its scan run against `src/lore/*.md`). No dash, no denial-then-assertion pair, no hedged simile, and *eleven* does not appear. Sentence length is under the lore baseline (median 14 words against 17), and *-ly* adverbs run at 3.2 a thousand words against 8.7. *Quiet* appears once, and it is the chapter's own word for the thin water. Three repetitions were varied (*in the later year*, from five to three; *went up to the High Captain*; *is in Syra's block of*). *At each change of shift* stays at three, since it is the desk's own term.

## Three choices he may want to make

None is a genuine dilemma, and nothing waits on them: each stands as recommended unless he says otherwise. Each opens with what he has already said.

1. **Whether the page carries the closing of the Dock Seven file.** What he has said: nothing on the closing of the file and lore pages, so far as the intakes searched show. `intake-2026-12-30-dock-seven.md` records that what answered at Dock Seven stays off the pages (his ruling of 11 December 2026), which this page keeps either way. The Season 7 index calls it *"The season this site works hardest not to spoil"*. The pages of Syra, Toval and Rook-7 already tell the closing.
   - (a) **Recommended.** Leave it off. The page stays a page about a room and its books, and a reader of Season 7 meets nothing of Season 15's end here.
   - (b) Add the one sentence given under *Chosen, not ruled*. The page would then say why a line whose grounds ended is still taken, which is the desk's own rule meeting an order.
2. **A picture of the room's own.** What he has said: every page carries an image, borrowed where need be (15 November 2026, for readability and for visual readers); image prompts are Opus's (29 November 2026).
   - (a) **Recommended.** Keep the borrowed frame, `chapters/s07e04c01.jpg`, for now. It shows the desk, the instruments and the drawer.
   - (b) Borrow `chapters/s15e01c01.jpg` in its place: the room with its door and a visitor standing at it. It shows the room more and the desk less.
   - (c) A new frame, prompted by Opus: the room with nobody in it, or the shelf of filled logs.
3. **The desk's form.** What he has said: nothing found. `images.md` records the desk under the window with four sealed housings as a guess, in the pass he asked for on 23 November 2026 (*"Write the image prompts for the new chapters."*). The prose has a desk, an end at a wall, instruments and a low drawer, and no window.
   - (a) **Recommended.** Leave it marked absent until a chapter says. The pictures stay impressions, and the page's body rests on none of them.
   - (b) Rule the pictures' form into the record. The page would gain two sentences, and `s15e01c01.jpg` and `s15e06c01.jpg`, where the desk's work is done at the table, would then disagree with it.
   - (c) Rule that the table and the desk are one. The two Season 7 frames would then disagree with it.

## Owed

- **A picture of its own, if he wants one.** The page borrows the filed picture of the desk at dawn. A frame of the room with nobody in it, or of the shelf of filled logs, would be Opus's to prompt. No picture is generated and no prompt is written here.
- **The desk's form.** Seams 6, 7 and 8 are the pictures' guesses against the prose. They are listed for Opus and for him, and nothing is changed.
- **More links, if wanted.** Four pages link it now. The plain-text mentions on the pages of Rook-7, Karla Wender, Sen, Cael and Wyn, and on `sufficient-cause.md`, could each take a link. That is a mechanical edit to published pages, left for Opus.
- **The chapters' `related:` lists** do not name the page, since no chapter is edited. *From the Archive* will show it under S01E02C03 through `revealed_by`.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/boundary-operations-room.md` (new).
- `src/lore/threshold-station.md`, `src/lore/dock-seven.md`, `src/characters/syra.md`, `src/characters/toval.md` (one link each).
- `story-bible/intake-2027-01-01-boundary-operations-room.md` (this note).
- `changelog.d/2027-01-01-boundary-operations-room.md`.
