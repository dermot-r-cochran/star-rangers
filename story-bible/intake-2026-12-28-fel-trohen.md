# Intake, 28 December 2026: the *Fel Trohen*, a vessel sheet and a lore page

**RULED 30 December 2026**, his *"All as recommended"* (`origin: accepted`), on the size of the *Fel Trohen*: (a), sheet O's figures stay as the working size, on the sheet only and off the page. The alternatives he did not take are (b) a size of his own and (c) a size never stated and no exterior pictured. The page is unchanged.

No question is open for him here that blocks anything, so `open-questions.md` gains no entry. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise: **chosen, not ruled, his to amend**. The figures are for Opus to check.

**What this is.** Two things for High Captain Karla Wender's command ship, which three chapters of Season 5 are set aboard or beside and which had neither.

- A design sheet, **sheet O** of `starship-design.md`. `images.md` says of the two filed frames of the ship's inside, *"The hull is not pictured."* and *"The ship still has no sheet."* O was free: N is the last sheet on `main`. Pull request #3172 merged while this was being made and added one line to sheet M, and this branch is rebased on it.
- A lore page, `src/lore/fel-trohen.md`, which gathers what the published chapters and pages say of the ship and marks the rest absent.

No chapter is edited and no `canon_facts` change. **No sentence of any other page is changed, and no other page gains a link.** No image is made and no image prompt is written. No glossary entry is added, no person is named for the first time, and no name is coined: not for a class, the yard, the previous High Captain, the theatre or the hull's mind. **The page carries no figure that is only on the sheet.** Drafted by Fable (Fable 5.2).

## His direction, and what he had already ruled

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on this page or this sheet. The work also passes the older tests of *When Fable may extend canon lore on its own* (31 October 2026): the page is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what a reader of Season 5 already knows.

**origin: his.** 17 October 2026, verbatim (`intake-2026-10-17.md`, *The command ship Fel Trohen*): *"One of the command ships is called Fel Trohen"*. That note records the name as left unglossed: whose language it is in, and what it means, are his if ever wanted. Nothing here touches either.

**origin: his.** 11 October 2026, verbatim (`starship-design.md`, principle 12): *"A High Captain's command ship is more like a mobile headquarters than a normal starship."*, *"Every High Captain needs a command ship especially for hosting a High Triumvirate or High Council session."* and *"Command Ships are often slower to arrive than a Line Ship or Star Captain's Flagship"*. Principle 12 ends: class, size and the reason for the slower arrival beyond what a headquarters hull is built for are his. They still are (*The open item*, below).

**origin: his.** 7 October 2026, verbatim (`starship-design.md`, head): *"Derive spaceship images from design principles and detailed blueprints where possible."* The sheet is owed under it before any picture of the hull.

**origin: accepted.** Three things the page and the sheet stand on were put to him earlier and ruled. His words are quoted from the notes that record them, with the options not taken.

| What this work relies on | His words | Recorded in | Not taken |
|---|---|---|---|
| The *Fel Trohen* is Wender's command ship | *"Wender's (Recommended)"* | `intake-2026-10-17.md`, *The command ship Fel Trohen* | another High Captain's; unassigned |
| Threshold Station is on a shore | *"Rule ground/coastal for the Threshold siting question"* | `open-questions.md`, *Threshold Station's siting* | orbital; an orbital station with a ground sub-station |
| Xenon and Lumbarian did not go across to the *Fel Trohen*, which came with its own machines on its own books | *"Yes, as recommended"*, to all twenty-one choices | `intake-2026-12-11-council-seated.md`, choice 8 (a) | (b) the *Sufficient Cause* was itself the ship they had served; (c) a posting at Wender's asking |

The third is relied on only to keep it off the page (*Kept clear of*). Everything else in this note is **origin: extension** of the direction of 15 December.

## The open item, and why nothing stops

`starship-design.md`, *Open items (his)*, holds this: *The High Captain's command ship (principle 12): its class name, its size, how a session is hosted, and whether it gets a sheet*. The `starship-design` skill says open items are his and are not guessed past. So:

- **The class name** is not coined. The sheet's heading is *A High Captain's command ship*.
- **How a session is hosted** is not chosen. The sheet places the room the chapter gives and stops.
- **The reason for the slower arrival** is not given beyond mass. The sheet shows by arithmetic that mass alone does not make three days of one, and leaves the rest unworked. It gives the yard's note no mechanism.
- **The size** is chosen, on the sheet only, so that the sums can be done. It is marked *chosen, not ruled* there and below, and none of it is on the page.

None of the four is needed by the page, so none blocks it. The item is annotated and not struck. Should he want to rule the size before a picture is made, the choices are: (a) leave sheet O's figures as the working size, which is recommended, since a picture needs some size and these are derived from the record's own hulls; (b) give a size of his own, and the sheet is reworked from it; (c) rule that a command ship's size is never stated, and that no exterior is pictured.

## The first check: nothing rules out a page or a sheet

Searched before anything was written: `src/`, `story-bible/`, `lib/` and `scripts/` for the ship's name, and `open-questions.md` and every intake for a ruling against a page, a sheet or a picture. The name is on ten pages or chapters under `src/` and in eleven notes. Nothing forbids this work.

- `images.md` (the Season 5 frames), twice: the ship has no sheet, and *"if either is to be seen from outside it should get one first"*. That is a statement that one was owed.
- `design-2026-12-22-cerebraun-high-captain.md`: the class, size and sheet of a command ship *"stay open in `starship-design.md`"*. That note is about the *Sea Room*. It also says a command ship outlasts its High Captains, *"as the* Fel Trohen *did"*, which is the chapter's *previous High Captain* and nothing more.
- `scripts/extract-designs.js` lists the hull with `sheet: null`. It is not edited here (*What is owed*).
- `lib/locked-pages.json` holds no page.

## The tier decision

**The page is ungated, at the general tier, as all its sources are.** The three chapters that name the ship are S05E00C02, S05E02C01 and S05E06C02, all in Season 5 and so in the thread `tissadelle-arc`, which names no tier in `lib/storyline-threads.js`. None has a `tier=` block (counted: 0, 0, 0). The pages used are `karla-wender.md`, `arashobal.md`, `star-rangers-command-hierarchy.md` and `ftl-mechanics.md`, and none carries a tag of the one gated thread. So **no detail on the page comes from a gated source, and nothing was left out on that account.** The page's tags are from the chapters' own, with `technology`, and with none of `undercover-pets.com`, `church-space`, `communion-of-the-called`, `cnoc-na-mbeach` or `christianity`.

**Later seasons are kept off the page.** The page stops at S05E06C02. Four things were left out on that account, and are in *Kept clear of* or *Seams*: Dock Seven; where the High Captain and her staff are from Season 6 on; that Xenon and Lumbarian did not go across, which is on their pages from the Season 15 follow-up; and the *Sea Room* and High Captain Hevoran, who are on two pages and in no chapter.

## What was read

In full: `CLAUDE.md`; S05E00C02, S05E02C01, S05E06C02; `src/characters/karla-wender.md`; `design-2026-12-22-cerebraun-high-captain.md`; `intake-2026-12-27-sufficient-cause.md`; `src/lore/sufficient-cause.md` and `src/lore/constant-margin.md` (the shape of the page); the principles, sheets B to E, I (to its table), L and N, and *Open items (his)* of `starship-design.md`; `src/lore/ftl-mechanics.md`; the `starship-design`, `twenty-ninth-century-look`, `narrative-prose` and `style-critic` skills; `changelog.d/README.md`.

By passage, found by search: every line under `src/` and `story-bible/` that names the ship; `star-rangers-command-hierarchy.md` (*The Ladder*, *Reading Rank at a Glance*, *Where an Order Has to Stop*); `arashobal.md`, `hevoran.md`, `lumbarian.md` and `xenon.md`; `intake-2026-10-17.md`, `intake-2026-11-20-continuity-seams.md`, `critic-read-2026-11-26-loose-ends.md` and `intake-2026-12-11-council-seated.md` at the places that name the ship; `images.md` at its two frames; `open-questions.md`, *Threshold Station's siting*; `the-fusion-ceiling.md` for the drive figures; `timekeeping-and-the-common-record.md` and `star-rangers-decision-and-communication.md` for how a message travels; `prose-style.md` for what it says of the Archive's voice; S05E06C03 and the chapters of Seasons 6, 7 and 15 only for where they put the High Captain, which the page does not use.

Searched and found empty: any page or sheet for the hull; any chapter but the three that names it; any line that gives its class, yard, year, length, mass, drive or registry, or a count of the people aboard; any name for the previous High Captain, the Principal or the theatre; any chapter that shows the Council sitting aboard it (S07E02C01 names the Council and *the table she sat at*, and places no sitting); any chapter that names High Captain Hevoran or the *Sea Room*.

## The page: what each statement rests on

In page order. *Narration* means a viewpoint block's plain narration.

| Statement on the page | Rests on |
|---|---|
| A command ship of the Star Rangers; Wender's from the late spring of 2831; Arashobal her chief of staff | S05E00C02 `canon_facts`; `karla-wender.md` |
| The record does not gloss the name | `star-rangers-command-hierarchy.md`, in its words |
| Every High Captain holds one; a headquarters that moves; no message outruns a hull; crewed for that work and not for flying; sessions of the Council and the Triumvirate hosted aboard | `star-rangers-command-hierarchy.md`, *The Ladder* |
| At a yard, crewed; across by the yard's own tender, which a High Captain does not do as a rule; her reason | S05E00C02, scene 3, narration. The reason is the chapter's own clause, not supplied |
| Long and deep; the two quotations | The same, quoted |
| No class, length or mass | An absence, searched for |
| The records deck, two decks; the files in sealed crates from the region's lines; the people who weigh them at the desks; the relay watch; the room with the long table and the seal | S05E00C02, scene 3 |
| The office the size of a Line Captain's cabin; the previous High Captain's; still looked it | The same |
| The outline of that officer's theatre chart, six weeks later | S05E02C01, scene 2, and its timestamp |
| The chief of staff's office beside it; *the staff office*; eight paces; the door open since the first day | S05E00C02, scene 3; S05E02C01, scene 1. See seam 4 |
| The flight deck small; the Principal, navigation track, boundary plate beside the rank bars; the instruments; she did not sit | S05E00C02, scene 3 |
| The hull's sheet and its transit column; one day, two and three; laden, always | The same |
| The yard's note; the alternatives by the turn of the day; *"That is the correct figure. Leave it."*; plan on three days; not changed | The same; `canon_facts`, fourth entry |
| A High Captain usually reaches a crisis after the ships she commands | `star-rangers-command-hierarchy.md`, in its words |
| Thirty hours on the relay; thirty going back; the station three days away | S05E02C01, scene 1, and its `description` |
| *"at yard, crewed"*; the schedule's three pages and four heads; every post filled from the lists but one | S05E00C02, scene 1 |
| The nomination written and not sent; Arashobal Krenyi; Chief beside her at Threshold; cooperation extended and never obtained; most of two days; asked; accepted and initialled; the whole of the move | S05E00C02, scenes 1 and 2, and `canon_facts`, second entry |
| The rank stays Chief; she runs the people who weigh the records; the post larger than a department; no authority of its own; an order from the staff is the High Captain's or nothing | S05E00C02, scene 2; `arashobal.md`, *The staff office* |
| The staff weighs everything before the High Captain is handed it | S05E02C01, scene 3 |
| *Nai* Arashobal, and Chief | `arashobal.md`, *On the name* |
| The pairing of 2829 did not lapse; the duty travelled to the ship | S05E00C02 `canon_facts`, third entry |
| Nobody else aboard is named | An absence, searched for |
| No ceremony; the tab changed in the flagship's lock; four rings, the cluster; the seal not seated, and why | S05E00C02, scene 3. The reason is the chapter's |
| Last to the flight deck; down to the records deck; the four pages, whose they were, and the first empty desk | S05E00C02, scenes 2 and 3 |
| The summary's figure; the draft in her own hand and what it told; down for fair copy and the relay | S05E02C01, scene 1, and `canon_facts`, first entry |
| Brought back unsent and unmarked; not a line to fault; correct for the corridor in the summary; nothing left to decide | S05E02C01, scenes 1 and 2. Arashobal's own words, given as hers |
| What the order that went out stated | `canon_facts`, first entry, in its words |
| The reply nine days later and its three points; the dock's cut-off moved; the Chief Pilot never saw the draft | `canon_facts`, second entry; scene 3 for the cut-off |
| The records deck kept the draft; the three filed together under the theatre's file number, in order | `canon_facts`, third entry |
| *"in at Threshold that week for the inspection review"*; she watched Shepherd read a bulletin and initialled the flag | S05E06C02, Wender's block |
| No later chapter names the ship | Searched: three chapters name it, and S05E06C02 is the last in story order |

## The sheet in brief, and its derived figures

Sheet O has the working for each. In brief, for the report and for Opus:

| Figure | Working | Mark |
|---|---|---|
| A day at the record's product is 531,202 km, 1.77 light-seconds | √(3,500 × 86,400³ ÷ 8) | derived |
| Every sub-light leg takes 1.98 times sheet N's time | (3,500 ÷ 450)^(1/3) | derived from chosen masses |
| Three times would need a product of 130 W/kg | 3,500 ÷ 27 | derived |
| The relay is 2.4 times as quick as the hull | 72 ÷ 30 | canon figures, divided |
| 54 aboard, berths for 60 | 1 + 1 + 16 + 12 + 12 + 4 + 2 + 2 + 4 | chosen |
| Rotor weight 0.60 g | 60 m × 3² rpm ÷ 895 | derived from chosen figures, which are sheets I's and N's |
| Four houses, 11,310 m³, of two decks each, 9.2 m and 9.5 m wide | 4 × π × 5² × 36; 2√(25 − 2²) and 2√(25 − 1.5²) | chosen |
| The shell, 132 m by 80 m, 605 t | (2π × 66 × 80 + 2π × 66²) × 10 kg/m² | chosen; the 10 kg/m² assumed |
| 4,000 t light, 8,000 t laden, 3.6 GW | eleven parts summed; × 2; sheet N's plant | chosen |
| 1 AU in 85.1 days at 1.13 thousandths of a g | *T* = [8*d*² ÷ 450]^(1/3) | derived |
| Radiators 17,011 m² | 3.6 GW ÷ 211,632 W per square metre of panel at 1,200 K | derived |
| About 350 m | 8 + 32 + 80 + 12 + 54 + 135 + 27 = 348 | chosen |

**On the page from the sheet: nothing.** The page has the chapters' figures only: 2831 and 2829; two decks; six weeks; eight paces; one, two and three days; thirty hours, twice; three days away; three pages; most of two days; four rings; four pages; three times in a month and the last tenth of the band; nine days. The count of people, the rotors, the houses, the shell, every mass and length, the plant, the radiators, the cradles, the boats and the storm cell are kept off it.

## Chosen, not ruled

All of it is Fable's, **chosen, not ruled, his to amend**, and each is **origin: extension** of the direction of 15 December.

| Choice | What was chosen | Note |
|---|---|---|
| The sheet's letter | O | N is the last on `main` |
| The sheet's heading | *A High Captain's command ship* | No class is coined |
| The count | 54 aboard and berths for 60, split as on the sheet | The chapters give no number. It stays inside the Lee-class's forty to sixty, which principle 11 calls the largest crew in the record |
| The schedule's heads | Read as three departments on the sheet | Seam 5. The page lists the four as the chapter does |
| Weight | Two rotors of two arms, turning opposite ways, floors 60 m out at 3 rpm | Sheets I's and N's figures. The rotors turn at the berth, which the chapter's desks and standing people need |
| The four houses | Records, staff, table and berth, of two decks each | The flight deck at the forward end of the records house's upper deck, from *"went down to the records deck"*. The records deck takes both decks, the chapter's *two decks of it* |
| The shell | A fixed unpressurised cylinder round the rotors, 132 m by 80 m | To meet *"long and deep"* and *"A building with a drive in it"*. The sheet gives it three uses and does not explain *"keep it dry"* |
| Mass and power | 4,000 t light, 8,000 t laden, sheet N's 3.6 GW plant | The product is 0.45 kW/kg against the record's 3.5. The records' 200 t is the least supported figure |
| Shielding | The water, and a storm cell for sixty inside the tanks | As sheet N. The chapters say nothing of it |
| The relay | Four seats, arrays on the shell, two cradles for couriers | No carrier is named or chosen |
| Boats and locks | Four boats, two locks at the collar | The chapters have only the yard's tender |
| The layout | About 350 m, seven sections | Sheet only |
| Stores | A year for sixty | Sheet only |
| Not chosen, on purpose | Whether the hull is fold-capable; a systems mind; how a session is hosted and how many sit; a mechanism for the yard's note; whether the name is painted | Each is said to be not chosen on the sheet |
| Weapons | Not mentioned on the page. The sheet has *unarmed, like every Ranger hull*, which is principle 12's own clause | |
| Title | *The Fel Trohen*, with the article | The chapters say *the* Fel Trohen, as the pages for the *Sufficient Cause* and the *Constant Margin* do |
| Pronoun | *it* | The chapters and the order say *she* and *her* of the ship. The other hull pages say *it*, and the Archive's page follows them. Quotations are left as written |
| Tense | Present for what the ship is and holds; past for what the chapters show happening in 2831 | `star-rangers-command-hierarchy.md` and `arashobal.md` use the present of the ship |
| Front matter | `category: Technology`, `known: specialist`, no `known_note`, no `era`, `revealed_by: s05e00c02`, no `image` | S05E00C02 is the first chapter in story order to name the hull. No `era`, as on the *Sufficient Cause*: the record does not hold the year the hull was built. No `known_note`, because any sentence there would say how widely the ship is known, which no source says |
| Tags | `fel-trohen`, then tags the chapters carry, then `technology` | See *The tier decision* |
| The opening line | That a command ship is not built to get anywhere first, and that the record first meets this one on the day its figure was read and left | The first clause is the hierarchy page's own. The second is S05E00C02, the first chapter in story order to name the ship, and its last `canon_facts` entry |
| How much of S05E02C01 the page retells | The draft, the return, the order, the reply and the filing, from the chapter's three `canon_facts` | Her thought of sending the three to her mentee is left to the chapter |
| The week at Threshold | One quotation and one sentence | Item sixteen, the coordinate and what the flag was for are left to the chapter |
| Links | None added to any other page | Owed to Opus |

## Marked absent on the page

The hull's class, builder and year. Its length and mass, how it is driven, how it looks beyond one sight of it, whether its name is painted. Who gave it its name, and when. How many serve aboard. The names of the Principal, the clerks and the people of the relay watch. The name of the previous High Captain, and when the ship changed hands. The theatre's name, extent, lines and posts. The yard's name. Any voyage before the spring of 2831. Whether the Council has sat aboard. What the yard's note would have changed, how far the far side of the theatre is, and how the three days are made up. Where the ship went after its week at Threshold.

## Kept clear of

- **The name.** Not translated, and no language is named for it. The page has the hierarchy page's own sentence, and marks who gave the name and when as not on record.
- **The yard and the previous High Captain.** Neither is named, placed or described. The page says that Wender knew the yard's name and that the chapter does not give it.
- **Motive.** Two reasons are on the page and both are the chapter's own words: why she took the tender, and why she did not seat the seal. Why she left the figure alone is not given. The long paragraph of S05E00C02 that follows it is hers and is left there.
- **Dock Seven**, and everything after early autumn 2831. The page does not name it.
- **The machines.** That Xenon and Lumbarian did not go across, and that the hull came with machines on its own books, are not on the page. The first is on their pages by way of Season 15. The second is accepted and on no page.
- **The *Sea Room* and High Captain Hevoran.** Neither is on the page. They are on two published pages and in no chapter.
- **The *Sufficient Cause*.** Not named or linked. Its page names the *Fel Trohen*, and a link back is Opus's.
- **The Council.** The page says where it sits and that a seal goes on when it sits. It gives no number of High Captains and no account of a session.
- **A mechanism for the yard's note**, on the page and on the sheet.
- No new named person, place, institution or date. No new physics, mechanism or remedy. Nothing against the peaceable present. Nothing on the *Never without Dermot* list.

## Seams found and not mended

Nine. No chapter, page or sheet is changed for any of them.

1. ***In at Threshold*, and a station on a shore.** S05E06C02 has *"the* Fel Trohen *being in at Threshold that week"*. S05E00C02 has a Star Captain's flagship *"on the dock"* at Threshold, and the *Fel Trohen* at a yard's berth, reached by tender. Threshold Station is ruled ground and coastal, and its Dock Seven has a harbour wall and thin water. How a star-going hull lies *in at* a shore station is said nowhere. It is the seam the *Sufficient Cause* note counts as its fifth, met from the other side. The page keeps the chapter's words, and the sheet works nothing at Threshold.
2. **Whose review.** In S05E06C02 Wender's block has Shepherd among *"Line Captains under fleet-inspection review"*, and the chapter's `canon_facts` have *"A Line Captain's fleet-inspection circuit"* giving Shepherd *"standing reason to review"* bulletins. One reads as a review of her, the other as a review by her. The page says *the inspection review*, in the chapter's words, and says of Shepherd only that she read a bulletin.
3. **Where the headquarters is after that week.** In S05E06C03 Wender has the news *"at 0447 by her own station's clock"* and is *"eleven hours away"*. The continuity note of 20 November left the line, on the ground that nothing puts her aboard the ship that night. From Season 6 on, the High Captain's office, her chief of staff and *"the staff office"* are at Threshold Station, for years (S06E06C01, S07E02C01, S07E07C02 and Season 15), and she writes into the station's standing orders over her own name. No chapter after S05E06C02 names the ship, says that the headquarters went ashore, or says where the hull lies. The hierarchy page has a theatre's command travel with its officer in the ship. The page marks only that no later chapter names the ship.
4. **One room or two.** S05E00C02 has *"A chief of staff's office beside it"*. S05E02C01 has Arashobal at a desk in *"the staff office"*, her door eight paces from *"the other door"*, a draft that comes back *"across the deck"*, and in scene 4 Arashobal *"at the other desk"*. Whether the staff office is the chief of staff's office, and where the people who weigh sit, is not said. The page gives both wordings and joins neither. The sheet puts the weighing desks and the two offices in one house.
5. **Three heads or four.** The schedule reads *"Records. Weighing. Relay. A watch across the whole theatre's traffic."* Scene 3 of the same chapter has *"A relay watch across the whole theatre's traffic."* The page lists four, as the schedule does, and elsewhere says a relay watch is kept. The sheet counts three departments.
6. **A day, and a light-year a day.** `ftl-mechanics.md` has a corridor advance a vessel *"on the order of one light-year per day"*, and calls that *"close to a ceiling"*. S05E00C02 has a Line Captain's ship make the far side of a theatre in a day. So either a theatre is about a light-year across by corridor at most, or it is crossed by fold, or *the far side* is nearer than it sounds. No page sizes a theatre, a region or a line. The sheet works no distance for that reason, and the page says that the record gives none.
7. **The machines that did not go across.** `xenon.md` and `lumbarian.md` say that when Wender took the *Fel Trohen* each *"did not go across with her"*, which reads as though each had been in her command before. The council note's accepted choice has the hull come *"with its own machines on its own books"*, which is on no page. No chapter gives Wender a thought of either of them. The *Sufficient Cause* note carries the last point as its third seam.
8. **A location with no scene.** S05E02C01's `location` has *"the staff office and the records deck"*. No scene of it is set on the records deck. A clerk comes up from it, and the deck is spoken of.
9. **A stale letter.** The open item of principle 12 asks whether the command ship *"gets a sheet (G)"*. G has been Antariksha's since the item was written. The item is annotated here with the sheet's true letter and is otherwise left.

**Noticed, and not counted as seams.** The relay crosses the theatre in thirty hours, slower than a Line Captain's ship and quicker than a Star Captain's flagship, which is consistent and is only added up on the sheet. `scripts/extract-designs.js` gives the hull the era *crewed 2831 UCSD*, where the chapter has it crewed by then and held before. Sheet N's item 10 already notes the two values of σ in use across sheets L and N. This sheet uses sheet N's.

## What is owed

- **The figures.** Done 28 December 2026: Opus 5.6 recomputed them, and they agree. It also read the page against the three chapters. As first written: Opus rechecks the fourteen numbered items at the foot of sheet O before anything is built on them.
- **A picture, which is Opus's.** The page has none, and no prompt was written. Under the rule that every page carries an image it is pending. Sheet O is the sheet to derive an exterior from, and every figure of it that a picture would need is *chosen, not ruled*. Until one is made, the page could borrow `chapters/s05e00c02.jpg`, the records deck, which is a filed frame of the same ship. The two lines of `images.md` that say the ship has no sheet are now out of date, and are Opus's to revise.
- **Links from other pages, which are Opus's.** The first mention of the ship on `karla-wender.md`, `arashobal.md`, `star-rangers-command-hierarchy.md`, `sufficient-cause.md`, `xenon.md` and `lumbarian.md`, and the Season 5 Episode 2 index. No sentence need change.
- **`related:` on the three chapters.** None names the page, and none was edited. *From the Archive* shows it under S05E00C02 through `revealed_by`, and *In the chapters* on the page shows the three it links.
- **`scripts/extract-designs.js`.** The hull's row has `sheet: null`, and sheet O has no `SHEET_FACTS` row. Both are for whoever regenerates the artefact at the next release. The script warns and does not fail.
- **Seam 3**, if he wants it said where the ship is in the later seasons. It is his: it would be new canon about a High Captain's headquarters.
- **The open item**, when a picture is wanted: the three choices under *The open item*, above.

## The four tests, and the list

Derived: every statement on the page is from a landed chapter or a published page, with its source above. It adds without moving anything: one new page and one new sheet. It closes no shadow and gives no remedy: the name, the yard, the previous High Captain, the theatre and the yard's note are each left where the chapters leave them, and the sheet refuses a mechanism for the note in so many words. A reader of Season 5 would recognise all of it. Of the *Never without Dermot* list, none is touched: no second singular exception, no exception to the peaceable present, nothing ruled unestablished, no designed body, no tier gate, no shut mystery.

## Where it lands

- `src/lore/fel-trohen.md` (new).
- `story-bible/starship-design.md`: sheet O after sheet N, one new entry under *Open items (his)*, and one sentence added to the entry for principle 12.
- `changelog.d/2026-12-28-fel-trohen.md`.
- This note.
