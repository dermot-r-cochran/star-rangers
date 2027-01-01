# Intake, 31 December 2026: the *Patience First*, a lore page

No question is put to him here, so `open-questions.md` gains no new entry; its watch item for the ship gains one line saying that this page now exists. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/patience-first.md`, for the modified survey vessel that left Eden Space Habitat in 2714 UCSD with six aboard. Eight chapters name the ship (S00E01C02, S00E02C01, S00E02C03, S00E03C01, S00E03C02, S00E07C01, S00E07C02, S04E02C02), with three timeline entries, seven character pages, five lore pages and two Codex entries, and it had no page. The page gathers what the published record says of the ship, the two of its crew it names, the morning it left, the Command's classification, the file that followed and the public line of 2732 UCSD. **It adds no fact.** It names no new person, gives no figure, dimension or hull detail, and designs nothing: there is no vessel sheet. No chapter, Codex entry or `canon_facts` line is edited. No image is made and no image prompt is written. Six pages gain one link each, on words already there. Drafted by Fable (Fable 5.2), at the brief of the coordinating session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His words

**origin: his.** 15 December 2026, verbatim, as `intake-2026-12-15-new-material.md` records it:

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction and not a ruling on the page below. He has not seen the page. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, it moves nothing, it closes no shadow and gives no remedy, and a reader of Season 0 and of Eden's page would know every line.

Two more of his words bind the page and are kept. 4 December 2026, on the terminus: *"Keep it shut until its own season"* (`open-questions.md`, the *Patience First* watch item). And his three choices of 13 December 2026, the third of which is *"Story bible until its season (Recommended)"* (`intake-2026-12-13-patience-first-krenyi-origin.md`). Nothing from that intake is on the page, and nothing on the page points toward it.

The brief's limits, kept: the terminus and the finding of 2732 UCSD are said only as published pages already say them; no invented crew name, figure, dimension, hull detail, motive or event; no vessel sheet; published chapters, Codex entries and `canon_facts` are fixed; seams are listed and not mended; no picture generated; only the pronouns the record gives.

## Confirmed before drafting

- **No page for the ship on `origin/main`** at `34cfdc93`. The only files named for it were the 2714 timeline entry and the 13 December intake.
- **No ruling that it should have none.** Every line of `story-bible/` that names the ship was read (58 files name it across `src/`, `lib/`, `scripts/` and `story-bible/`). The rulings are about the terminus and the finding of 2732, which stay shut, and none bars a page for the ship. The watch item says *"Check this list before any page touches Patience First"*, and the list was checked.
- **A sheet is not owed.** `starship-design.md` holds the rule that a vessel gets a sheet before it gets a picture. No picture of the vessel is made, and the borrowed frame shows a passage and a hatch.
- `lib/locked-pages.json` is empty, so none of the six pages that gain a link is locked.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` and `style-critic` skills, and `prose-style.md` in its governing sections (1, 2, 7 to 10); S00E01C02, S00E02C01, S00E07C01 and S00E07C02, prose and front matter; `src/lore/constant-margin.md` and `intake-2026-12-26-constant-margin.md` (the sister page and the shape of this note); `src/lore/casualty-correspondence-office.md`; the pages of Wren and Adaeze Okafor; the 2714 timeline entry; `intake-2026-12-13-patience-first-krenyi-origin.md`; `intake-2026-12-15-new-material.md`; the watch item in `open-questions.md`.

By passage, found by a search of every `.md`, `.js` and `.json` file under `src/`, `lib/`, `scripts/` and `story-bible/` for *Patience First*, *Fenwick*, *Okafor*, *terminus*, *2732*, *six families* and *working file*: S00E02C03, S00E03C01, S00E03C02 and S04E02C02, each passage with the paragraphs around it and its `canon_facts`; the timeline entries for 2719 and 2723; `eden-space-habitat.md`, `formation-of-star-rangers.md` and `solar-command.md`; the pages of Beatrix Kilbride, Rutger Voss, Sildron Drey, Ysolde Pitch and Imogen Petrakis; `src/codex/marked-absences.md` and `bound-in-behind-it.md`; `lib/season-backs/s00.md`; `starship-design.md` (principle 11, and the line on survey vessels); `images.md` (the entries for `wren-okafor.jpg`, `adaeze-okafor.jpg` and `s00e01c02.jpg`, and the table of timeline pictures); `known-in-story.md`; the lore schema in `lib/content-schema.js` and `src/_includes/lore-entry.njk`; the rule tables of `scripts/extract-designs.js`, `extract-arcs.js` and `extract-timeline.js` that name the ship; `intake-2026-12-25-casualty-correspondence-office.md`, its seams; `intake-2026-12-31-halvard-osei.md` and `intake-2026-12-30-dock-seven.md` for the present shape of an intake.

The borrowed picture, `src/images/chapters/s00e01c02.jpg`, was opened and looked at.

Searched and found empty: a sheet for the ship; any class, size, mass, drive, builder, owner, registry or earlier work for the hull; any statement of what was modified, by whom or where; any name for the other four aboard, or a trade for any of them; a second name for Fenwick; any statement of where any of the six lived; any hour or day for the undock; any reading from inside the corridor or past the threshold; any finding of the inquiry beyond the classification, or the names of its committee; three of the file's seven items; any mention of the Corps' working file after the last week of 2723; any published line about 2732 beyond those quoted below.

## What is quoted

Every italic run on the page other than a ship's name is the record's own text. A script checked all sixteen as exact runs of the file named here, with typographic and straight quotation marks treated alike. Two plain sentences taken whole from Eden's page were checked the same way.

| Source | Quoted on the page |
|---|---|
| S00E01C02, Okafor's block (narration) | *deserved whatever the crew turned out to be short of.* |
| S00E01C02, Pitch's block (speech) | *"I can't tell you the terminus is safe. I can only tell you nobody has ever been in a position to tell you it isn't."*; *"That's the whole reason to go, Doctor. Somebody has to be the first person in a position to say either."* |
| S00E01C02, Okafor's block (speech) | *"That's not an argument for waiting,"*; *"Waiting hasn't produced guidance in two years. It's produced three more monitoring officers standing at a docking ring with nothing to monitor."* |
| S00E01C02, Okafor's block (the note) | *manifest lists a transit profile inconsistent with any authorised operational envelope on file.* (lower-case *m*, as this chapter gives it) |
| S00E02C01, Adaeze's block (the form letter, its first sentence) | *The Military Space Command regrets to confirm … or survivor support.* |
| S00E02C01, Voss's block (speech) | *"The classification isn't wrong on its own terms. Patience First genuinely wasn't authorised."* |
| S00E07C01, Kilbride's block (Voss's speech) | *"this Command's account of why the questions weren't its to answer."* |
| S00E03C01 and S00E03C02 (the charter's clause) | *The open questions from the Patience First disappearance are part of the Survey Corps' founding research mandate.* |
| S00E07C02, Pitch's last block (her paragraph of the letter) | *Nothing at or past the terminus had been measured when* Patience First *left, and nothing has been measured there since.*; *I cannot tell you what happened to her. No one can yet, and I will not let my work be read as though it could.* |
| S00E07C02, Pitch's first block (the order and her amendment) | *remains unconfirmed*; *has not been measured. The model makes no statement about it.* |
| `eden-space-habitat.md`, its last paragraph | *they were found by entities who were not human, not Krenyi, and not mechanical—and who had been waiting for someone to arrive.* Also, in plain type: *Patience First was found in 2732 UCSD. The crew were alive.* and *The classified record contains the full account. Publicly, only this is stated:* |

## What each statement on the page rests on

In page order.

| Statement on the page | Rests on |
|---|---|
| A modified survey vessel | The 2714 timeline entry, summary and body. No chapter uses the words. See seam 3 |
| Left Eden in the early autumn of 2714 UCSD with six aboard, without the Command's authorisation | S00E01C02, `timestamp` and `canon_facts`; the form letter |
| The natural fold route that passes the habitat; the model the *Constant Margin* had flown on two years before | `eden-space-habitat.md`; S00E01C02 `canon_facts`; the sister page's wording for the route |
| A purpose no expedition had yet attempted: past the confirmed transit point, to investigate conditions at the terminus | S00E01C02 `canon_facts`; the timeline entry |
| It did not return | The timeline entry; `eden-space-habitat.md` |
| Twice the *Constant Margin*'s complement, put down to the larger scope | The timeline entry's canon facts: *"reflecting its more ambitious mission scope"* |
| An airlock of Eden's docking ring, at the end of a last corridor | S00E01C02, `location` and Okafor's block: *"walking the last corridor to the airlock"* |
| A cramped analysis bay; the chapter does not place it | S00E01C02. See seam 9 |
| Class, size, drive, builder, owner and survey not on record; what was modified, by whom and where | Absences, each searched for |
| The Survey Corps founded nine years after the ship left | The 2723 timeline entry; 2723 − 2714. The placing is **chosen** (choice 6) |
| The *Constant Margin*'s hours of modification under three names; nothing of the kind for this ship | S00E01C01, by way of the sister page; an absence |
| Six names on the manifest; the record gives two | S00E01C02; a search |
| The captain Fenwick; *her*; one name | S00E01C02: *"four years working under her"*; `lib/season-backs/s00.md` |
| Okafor the boundary analyst, four years under Fenwick; insisted on all six names; did not doubt her captain | S00E01C02, Okafor's block and `povs` label |
| Four months' training with Kilbride; the question and the answer; an instrument bay | S00E03C02, Kilbride's block. See seams 9 and 11 |
| The other four not named and given no trade | An absence, searched for |
| Six families wrote when the ship did not come back; one person named | S00E07C01, Voss's speech; S00E02C01 `canon_facts`; a search |
| The model Pitch's; confirmed for the corridor transit only; nothing at or past the terminus measured, tested or confirmed | S00E01C02 `canon_facts`, in its words |
| Okafor asked to see Pitch; had read the data both ways and the full instrument log; could give the page | S00E01C02, Pitch's block; S00E07C02, Pitch's paragraph (*"could give me the page"*) |
| She put it to Fenwick once, in the analysis bay; Fenwick asked whether Pitch was wrong; no; still recommending they go | S00E01C02, Okafor's block |
| No operational guidance in the two years since the first transit | S00E01C02 `canon_facts` |
| Fenwick did not answer as though it required an answer; Okafor took that for agreement | S00E01C02. The second half is Okafor's reading, and is given as hers |
| The liaison's note; *his predecessor*; nearly word for word | S00E01C02, Okafor's block. See seam 4 |
| Pitch did not go to the ring; began a report she hoped never to file | S00E01C02, Pitch's block; S00E07C02 `canon_facts` |
| Still not filed nine years on; the inquiry had asked her for the instrument record and nothing else; the lower drawer, every version | S00E07C02, Pitch's last block; 2723 − 2714 |
| The corridor took the ship as the logs said, to the same margin | S00E01C02, Okafor's block |
| The last reading anyone at Eden was placed to confirm | S00E01C02: *"the last data point … that anyone back at Eden would ever be able to confirm against her own instruments"*. A reading (choice 13) |
| Eden's instrument record of the ship runs up to the corridor threshold | S00E07C01, Voss's block: one of the file's items. A reading (choice 14) |
| Further than anyone's instruments had ever gone | S00E01C02, in its words |
| No message outruns the hull; Eden had no word to wait for but the ship | `ftl-mechanics.md`, as the sister page uses it; S00E07C02 (*"Nothing would outrun the hull this morning either"*). The second half is a derivation (choice 12) |
| An inquiry, a committee, the classification, no further obligation to next of kin | S00E02C01 `canon_facts`; `eden-space-habitat.md` |
| Signed in 2715 UCSD by the Director of Operations, Sildron Drey; a delegate's question in 2719 and her answer | Her page; S00E02C03, her block; *Bound In Behind It* agrees |
| The families had it as a letter from the Casualty Correspondence Office | S00E02C01; that office's page |
| Voss a lieutenant of the office; what he told the visitor | S00E02C01, his block. *True as far as it went* is a gloss (choice 16) |
| What the inquiry found beyond the classification is not on record | An absence |
| Seven items, four of them named | S00E07C01, Voss's first block. A reading (choice 17) |
| Voss a commodore in 2723; his words for the record | S00E07C01, `povs` label and Kilbride's block |
| The families' pressure part of what forced the hearing | S00E02C01 `canon_facts` |
| The hearing's finding on the disappearance file | `formation-of-star-rangers.md`, in its words. See seam 2 |
| The Accords of 2722 settled the file by name in a schedule of release, to the body the charter would create, on its request | S00E07C01, Voss's first block and `canon_facts`; the year from the 2719 timeline entry |
| The clause, four lines below the founding assets | S00E03C01 (*"four lines down"*); S00E03C02; S00E07C01 |
| An ongoing commitment and not a resolved one | S00E03C02 `canon_facts` |
| Kilbride's reading: a line open for all six, neither promising a recovery nor foreclosing one | S00E03C02, her block, given as hers |
| First among the unanswered questions inherited; no answer when the charter was signed | `formation-of-star-rangers.md`, *What the Star Rangers Inherited*. See seam 6 |
| The request late in 2723; Voss countersigned the same day; Kilbride collected seven items at the registry counter of Solar Command and signed seven times; the log given with them | S00E07C01, `canon_facts` and both blocks; `solar-command.md` |
| The working file opened at Eden in Kilbride's name | S00E07C01 `canon_facts` |
| The letter to the six families; no recovery promised and none foreclosed; Pitch's paragraph; whether the letters arrived | S00E07C02 `canon_facts` and Pitch's last block |
| An order of the Corps in the same week; *remains unconfirmed*; her reason; her amendment | S00E07C02, Pitch's first block; the week from its `timestamp` and `canon_facts` |
| The record does not follow the working file past that week | An absence, searched for |
| Found in 2732 UCSD; the crew alive | The timeline entry; `eden-space-habitat.md`; Wren Okafor's page; *Marked Absences* |
| Unconfirmed for eighteen years | `eden-space-habitat.md`; the timeline entry; 2732 − 2714 |
| The classified record contains the full account; the public line | `eden-space-habitat.md`, its last paragraph, in its words and with its link |
| What the crew encountered at the terminus is not part of this record | The timeline entry and Wren Okafor's page, in their words |
| Sen's paper files the terminus as sealed, the rarest kind; nothing missing; a shelf-mark; a seal never pretended otherwise | `src/codex/marked-absences.md`, given as its author's |
| The Mayor of Eden in 2827; three requests; her reasoning; the committee's ground; the ship more than a century old | S04E02C02, her block; her page for the reasoning; 2827 − 2714 = 113. See seam 7 |
| What the record does not hold | Absences, each searched for |

## Kept clear of

- **The terminus.** The page says that nothing there had been measured when the ship left or by the end of 2723, that the full account is classified, and that what the crew encountered is not part of this record. It says nothing of what is there, how far it is, or whether the ship reached it.
- **The finding of 2732.** Four published statements and no more: found in that year; the crew alive; the full account classified; the one public sentence about who found them, quoted whole from Eden's page. The page does not use *rescue*, does not say the crew came home, and names no finder. *Recovery* appears only in the charter clause as Kilbride read it and in the Corps' letter, as the chapters have it. Of the ship it says *did not return* and *did not come back*, never *lost*: the Corps' own letter of 2723 would not use the word.
- **The intake of 13 December 2026.** Nothing in it is on the page, and no sentence was written to lean toward it. The Krenyi are named once, inside the quoted public line, as Eden's page names them. The page says nothing of who the finders were, of any other people, or of anyone's origin.
- **The absences about 2732** are the watch item's own list (*where the terminus is … whether or when the crew came back … what the families heard*) and the two character pages' own marks. *Who did the finding* is deliberately not listed as an absence, since the public line speaks to it and the page adds nothing to that line.
- **The four unnamed crew.** No name, trade, number of years or family.
- **Fenwick.** One name, the chapter's one pronoun, the captaincy, and Okafor's four years under her. No first name and no history. The page does not mention the novice of the Five Islands who shares the surname; Wren Okafor's page already says the record marks nothing between them.
- **The hull.** No class, size, mass, drive, power, builder, owner, registry, layout or look. No sheet.
- **The name.** No gloss, and nothing is drawn from the word *patience*.
- **Interior.** Okafor's wanting, her private assessment of the Command and her reflection *"if there proved to be an afterward at all"* stay in her block. Six things come from inside a block, each given as that person's: why Okafor picked the crew herself and that she did not doubt her captain (her own page carries the first), that she took her captain's silence for agreement, Pitch's hope never to file her report, Pitch's reason for striking a word, and Kilbride's reading of the charter's clause.
- **A verdict.** The page does not call the flight reckless or right, and does not call the classification unjust. Drey's and Voss's words stand for the Command.
- **The letter's date and the visit.** They are on the office's page. See seam 1.
- No new named person, institution or date. No new physics, mechanism or remedy. Nothing against the peaceable present. No tier gate. Nothing on the *Never without Dermot* list beyond repeating what is published of a shut mystery.

## Marked absent on the page

Of the hull: class and size, mass, drive and power, builder and date, owner, the survey it served, what was modified and by whom, who named it. Of the six: four names, a second name for the captain, any trade but the analyst's, where any of them lived, their families but for one sister. Of the flight: the day and hour of undock, the corridor from inside, how far past the threshold the ship went, how long it took and what its instruments read. Of the inquiry: its committee's names, three of seven items, any finding beyond the classification. Of the working file: what the Corps made of the instrument record, who held the file after Kilbride, whether it was closed. Of 2732: where the ship was found, what became of the hull, where the six went afterwards, what their families learned.

Not stated and not marked: whether the liaison's note was signed by anyone in 2714; whether the other five trained with Kilbride; whether the classified record of 2732 is the file of 2719 or of 2723 (seam 2).

## Chosen, not ruled

Each is **origin: extension**, of the direction of 15 December 2026 and the rule of 31 October 2026. None says anything new about the world. All are his to amend.

| | Choice | What was chosen | Note |
|---|---|---|---|
| 1 | Title | *The Patience First* | As *The Constant Margin* and *The Kalypsis Dawn* are titled |
| 2 | Front matter | `category: Technology`; `era: historical`; `revealed_by: s00e01c02`; tags as the sister page's, with `patience-first` and `okafor` | S00E01C02 is the first chapter in story order to name the ship. No tag puts the page on the children's edition |
| 3 | `known:` and its note | `learned`; *That the ship left, did not return and was found eighteen years later is on the open record. The full account of what its crew met is classified.* | Both sentences restate Eden's page, which is `common`. `learned` is the sister page's value. **The other course** is `common`, since a Mayor argues from the ship in 2827 |
| 4 | The picture | `chapters/s00e01c02.jpg` is borrowed, with that chapter's own alt text | The frame of the departure, which the 2714 timeline entry already borrows. It shows a passage, a hatch and four people, and no ship. The alt text was checked against the picture. **The other course** is none, as on the sister page. Not taken: `characters/wren-okafor.jpg`, which would make the page hers |
| 5 | Past tense, and the opening line | *The record holds the morning the* Patience First *left and the year it was found. Between the two it holds paper, and the paper stops nine years short.* | A framing. It states that nothing is on record of the ship between the last week of 2723 and 2732, which a search bears out. It may be cut |
| 6 | The Survey Corps, nine years after | One sentence placing the corps' founding after the flight | So that *survey vessel* is not read as a Survey Corps hull. See seam 3. It may be cut |
| 7 | *Nothing of the kind is on record for the* Patience First | A comparison with the sister ship's modification record | It may be cut |
| 8 | Fenwick's pronoun | *her* | From one phrase of Okafor's block |
| 9 | The crew, as Okafor's choosing | Her reason is quoted from the narration of her own block and given as what she held | As on her own page |
| 10 | *Okafor took that for agreement* | Her reading of her captain, given as hers | The other course is to stop at *as though it required an answer* |
| 11 | The line about *the second time* | Used, in the chapter's words | The sister page left it out (its seam 7). It is Kilbride's one recorded word to anyone of this crew |
| 12 | *so Eden had no word to wait for but the ship itself* | A derivation from the FTL page | As the sister page derives the same for 2712. It may be cut |
| 13 | *The last reading of the flight that anyone at Eden was placed to confirm* | A reading of one sentence in Okafor's block | The chapter's *"her own instruments"* may be Okafor's or Eden's; the page's wording holds on both |
| 14 | *Eden's instrument record of the ship runs up to the corridor threshold* | The file's third named item is read as the record of this flight | The item is in an inquiry record of this ship and no other |
| 15 | The letter | Its first sentence only, undated, with the office's page named as holding the rest | So that the page stands clear of seam 1 |
| 16 | *True as far as it went* | A gloss on Voss's two sentences | The other course is to quote them bare |
| 17 | *Four of them are named* | Voss's block gives *"seven of them"* and then lists four things | The other three are marked absent |
| 18 | The Accords' schedule | Given from Voss's memory of it in his block, with the canon fact | The year 2722 is the 2719 timeline entry's |
| 19 | Pitch's amendment | Two sentences on why she struck *remains unconfirmed*, paraphrased from her block | It is the record's most exact statement of what was known of the terminus at the last date before 2732 |
| 20 | The section *Found* | The four published statements, the public line quoted whole with its link, and Sen's paper by name | **The other courses:** point to Eden's page and quote nothing; or leave Sen's paper out, since a lore page is citing a Codex entry (it is cited as its author's, as the proverbs page cites it) |
| 21 | *This page adds nothing to the public line* | A stated limit | It may be cut |
| 22 | The section *A Century On* | One use of the ship in 2827, from Season 4 | Her reasoning is given as hers (seam 7). The section may be cut whole |
| 23 | The absences named for 2732 | *where the ship was found, what became of the hull, where the six went afterwards, or what their families learned* | Naming them claims none. See *Kept clear of* |
| 24 | Sections and their order | The hull, six names, what it went to do, the morning, the classification, the hearing and the charter, the file, found, a century on, what is not held | |
| 25 | The six links | The first body mention of the ship on `constant-margin.md`, `eden-space-habitat.md`, `formation-of-star-rangers.md`, `casualty-correspondence-office.md`, `wren-okafor.md` and the 2714 timeline entry | Links only. No word on any page is changed. `extract-designs.js` strips links before it matches its anchor on Eden's page |
| 26 | The watch item | One line added to the *Patience First* watch item in `open-questions.md` | So that the list its season must land on names every page that carries the facts |

## Figures, for Opus to check

Copied, each from the place named:

1. **2714 UCSD, early autumn; six aboard; two years after the first transit**: S00E01C02.
2. **Four years** under Fenwick: S00E01C02. **Four months** of training: S00E03C02.
3. **Three more** monitoring officers: inside a quotation, S00E01C02.
4. **2715** (the signature): Drey's page and S00E02C03. **2719** (the hearing); **2722** (the Accords): the 2719 timeline entry. **2723** (the charter, the release, the letter).
5. **Seven** items; **seven** signatures: S00E07C01. **Four lines** below the assets: S00E03C01, S00E03C02, S00E07C01.
6. **2732**; **eighteen years**: `eden-space-habitat.md` and the timeline entry.
7. **2827**; **three times**: S04E02C02.

Computed here, to be redone:

8. **Twice** the complement: 6 = 2 × 3 (the timeline entry says it).
9. **Nine years after the ship left** (the Survey Corps): 2723 − 2714.
10. **Nine years later** (the report in the drawer): the last week of 2723, from the autumn of 2714. Pitch's block has *"for nine years"*.
11. **Nine years short** (the paper): 2732 − 2723.
12. **More than a century old** in 2827: 113 years; the chapter's words.
13. **Two** of six names; **four** unnamed; **four** of seven items named, **three** not.
14. **Eight chapters** name the ship: a search of `src/seasons/` for the name finds the eight listed at the top and no other.
15. **Sixteen** italic runs, all found in their sources, and two plain sentences from Eden's page.

## Seams found and not mended

1. **The letter and the signature** (carried from `intake-2026-12-25-casualty-correspondence-office.md`, seam 2). The ship left in the early autumn of 2714. The visit is *2715, One Year After*, and the letter was then eleven months old, so the letter is of late 2714. Drey signed the liability classification *in 2715*. The letter that states the classification's consequence seems to be earlier than the signature on it. The letter also puts the ship *outside the scope of … inquiry findings*, while the inquiry kept minutes and a record of seven items. A reading is available (the office wrote on an interim position), and no chapter gives it. The page dates the signature, leaves the letter undated and sequences neither.
2. **Four files, or one.** The hearing of 2719 has *"the classified Patience First disappearance file"* (`formation-of-star-rangers.md`). The Accords schedule *"the inquiry record … and the instrument data lodged with it"* for release, and S00E07C01 never calls that record classified, though it calls the log beside it *Unclassified*. The Corps then opens a *working file* at Eden. Of 2732, Eden's page has *"The classified record contains the full account"*, the timeline entry has *"not part of this record"*, and *Marked Absences* has *"held in the classified record"* with a shelf-mark. Whether these are one file grown or several, who classified the account of 2732, and whether the working file became it, no page says. *Classification* also carries two senses, the liability ruling and secrecy. The page uses each source's own words and stops the working file where the chapters stop.
3. **A survey vessel, nine years before the Survey Corps.** Only the 2714 timeline entry calls the ship *"a modified survey vessel"*. No chapter gives it a type. No page says whose survey it had served in 2714, when the corps of that name did not exist, or whether *modified* means what it means of the *Constant Margin* (Eden's page: *"using modified Eden hardware"*). The page marks all three.
4. **The liaison and his predecessor.** In Pitch's block of S00E01C02, *"The monitoring officer who used to stand at the docking ring … now had three colleagues"*, which reads as the same man with three more. In Okafor's block of the same chapter, *"The MSC's liaison had filed the same note his predecessor filed for Constant Margin"*, which reads as a different man. S00E01C01 calls the filer of 2712 the monitoring officer. Whether the liaison is one of the four, and whether the first officer had moved on, is not said. The page uses Okafor's words.
5. **Three founding assets, or four.** The charter's preamble lists three (S00E03C02; the 2723 timeline entry). `formation-of-star-rangers.md` says the Rangers *"began with"* four, adding *"the partial data left by the disappearance of Patience First"*. S00E07C01 has that data released to the Corps late in 2723, months after the signing. They stand together if *began with* is loose. The page gives the clause and the release and does not call the data a founding asset.
6. **A question nobody could have asked in 2723.** The same page lists, among the questions inherited when the charter was signed, *"Were the entities they met still there?"*. In 2723 nothing of the ship's fate was known (S00E02C01 `canon_facts`; Pitch's paragraph: *"No one can yet"*), and the entities enter the public record with the finding of 2732. Its first question, *"What had Patience First's crew encountered at the fold terminus?"*, assumes an encounter in the same way. Both read as the Archive writing from its own present. The page uses the first and not the second. The 3 October pass fixed a like slip on that page (*recovery* for *disappearance*).
7. **Residents.** Petrakis's page has the disappearance happen *"to residents who trusted the habitat's compliance framework to have caught the risk in time"*. No chapter of Season 0 says that any of the six lived at Eden, and Okafor's block has her go because she held the Command's framework incapable of answering, which is not trust in it. It is a Mayor's reasoning a century on. The page gives it as hers and marks where the six lived as not on record.
8. **Threshold, transit point, terminus** (carried from the sister page's intake, seam 2). In S00E01C02 Pitch says *"Constant Margin turned around at the threshold. You're not turning around at the threshold."* S00E06C01 fixes *the threshold* as the Eden side and *the confirmed transit point* as where the hauler turned. The file's item, *"the Eden instrument record up to the corridor threshold"*, uses the Eden-side sense. The watch item in `open-questions.md` has a third phrase, *the corridor's crossing point*. The page uses S00E06C01's senses.
9. **Two bays, neither placed.** Okafor speaks to Fenwick *"in the cramped analysis bay"* (S00E01C02). She trained with Kilbride, and mentioned her sister, *"in the instrument bay"* (S00E03C02, S00E07C01, S00E07C02). Her portrait's alt text has *"a narrow instrument bay"*. `images.md` places that bay aboard the ship; no published sentence places either. They may be one room. The page names each where its chapter does and says the chapter does not place the first.
10. **Who took the ship out.** Fenwick is captain and *"the person who'd have to act on it"*; Okafor picks the crew and recommends that they go. Pitch's page has *"when Wren Okafor took Patience First out"*. The page gives each her part as S00E01C02 does.
11. **The second time** (carried from the sister page's intake, seam 7). Okafor asks whether the corridor *"got easier the second time"*, and Kilbride answers as one who knows. S00E06C01 has the transit *"flown out and back once, in 2712"*. It reads as the passage home. The page quotes the question as asked.
12. **Read, though classified** (carried from the sister page's intake, seam 8). The Command classified the *Constant Margin* data in 2712. In 2714 Okafor has read *"everything the committee's still sitting on"*. The page says what she had read and not how she came by it.
13. **Six families, one year in** (carried from the office's intake, seam 3). In 2715 Voss already speaks of *"six different families, in writing, for years"*. The page says only that six families wrote.
14. **A rule table that is wrong about the sister ship.** `scripts/extract-designs.js` gives the *Constant Margin*'s owner as *"out of Eden; Ysolde Pitch's command"*. Kilbride was its captain, and Pitch never left her desk. It is a derived view and not canon, and it is not this page's to change.

## Wanted links, none made

- `src/characters/adaeze-okafor.md`, *boundary analyst of* Patience First, in *Known History*.
- `src/lore/solar-command.md`, *the* Patience First *inquiry record*, in the section on the registry counter.
- The timeline entries for 2719 (*the unresolved disappearance of* Patience First) and 2723 (the canon fact).
- The pages of Beatrix Kilbride, Ysolde Pitch, Rutger Voss (its `description` only), Sildron Drey and Imogen Petrakis, at each one's first mention. Petrakis's page is on the children's edition, which does not carry the new page.
- `src/codex/marked-absences.md` and `bound-in-behind-it.md`: not wanted. Each is its author's text.
- Chapter prose is not linked by name, and no chapter's `related:` list was touched. *From the Archive* will show the page under S00E01C02 through `revealed_by`, and *In the chapters* on the page will show the seven chapters it links.

## What is owed

- **The figures above (Opus).**
- **The canon check** of a Fable draft: every fact, link and qualification against the sources named above, and above all the section *Found* against the watch item and the 13 December intake.
- **A Benevolent Critic read.** None was run by a second reader. The drafter's own read moved three one-line paragraphs into their neighbours and corrected a chapter title. The style scan was run (`style-scan.py` against `src/lore/*.md`: no machine shape flagged; *does not* at 1.4 times the baseline, which is the marked absences; the dash at 0.2 times, and the one dash is Eden's, inside the quoted public line).
- **Choice 3**, `known:`, and **choice 4**, the picture, which Opus may settle.
- **A picture of the ship itself** is not owed and cannot be made: it would need a sheet in `starship-design.md`, and a sheet would design the hull, which the brief ruled out. If one is ever wanted it is Fable's design and his to rule.
- **The wanted links**, where Opus judges them worth a mechanical change.
- **Seams 1 and 6**, for Opus to triage. Seam 6 would be a clarification on an unlocked page.
- **Seam 14**, a one-line fix to a rule table, for whoever next runs the extract scripts.
- `lib/season-backs/s00.md` is not touched. Its rule binds new chapters, and its line for the ship stands.
- `scripts/ruling-check.py` was run on this intake.

## Where it lands

- `src/lore/patience-first.md`, new.
- `src/lore/constant-margin.md`, `src/lore/eden-space-habitat.md`, `src/lore/formation-of-star-rangers.md`, `src/lore/casualty-correspondence-office.md`, `src/characters/wren-okafor.md` and `src/timeline/2714-patience-first-departs.md`: one link each, on words already there.
- `story-bible/open-questions.md`: one line in the *Patience First* watch item.
- `changelog.d/2026-12-31-patience-first.md`.
