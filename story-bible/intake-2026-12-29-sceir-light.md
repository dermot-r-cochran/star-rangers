# Intake, 29 December 2026: the Sceir Light, a location page

**RULED 30 December 2026**, his *"All as recommended"* (`origin: accepted`), on one choice listed under *Chosen, not ruled*: the sentence on the shore, *"a plate at a time"*, stays on the page. The alternative he did not take was to cut it and leave the sentence in its chapter. The page is unchanged.

No question is put to him here, so `open-questions.md` gains no entry. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and the pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/sceir-light.md`, titled *Sceir Light*: the navigational light at the end of its shingle spit on the shore below Threshold Station, with its tower, its ground room, its stair and the shelf its register lives on. Four Season 1 chapters carry the light in their `location:` line (S01E00C10, S01E01C03, S01E04C02, S01E06C01), two more name it or see it (S01E01C04, S01E04C01), and until now it had no page, though its attendant and its Board each have one. The page is the place. It gathers what the chapters and the published pages say of the spit, the tower, the room, the stair, the lamp and the shore in sight. For what the Board asks and what the register holds it links `src/lore/lights-board.md` and `src/characters/nuala-beirne.md`, and repeats as little of them as a page about a light can.

**It designs nothing.** It invents no person, date, figure, custom or mechanism. Where it says in the Archive's voice something a chapter gives in one character's block, the statement is listed below as chosen. No chapter is edited, no `canon_facts` change, no other page is changed and none gains a link. No image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from another session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a fill choice under that direction. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what a reader of Season 1 already knows.

## The rulings the page was written to

These are his, recorded elsewhere, and are not relabelled here.

- **The coast stays unnamed.** `earth-2826.md`: *"Nothing here names the coast"*, and *"Dermot ruled that the coast stays unnamed"*. The page says *on Earth* and *the shore below Threshold Station*, and gives only the bearings the chapters themselves print. *Sceir* is not glossed.
- **The register and the timekeeper**, 18 November 2026 (`intake-2026-11-18.md`; `open-questions.md`, *The hand-kept ledger near the boundary, and the Sceir Light's clock in 2826 form*). The keeper reads and sets a mechanical movement and writes the time by hand. The clock's form (19 November) is proposed, and binds prompts and films only. The page says nothing of the clock's form, and does not say *mechanical*: the Board's page already does.
- **How the corrections relate to the forty seconds is not established** (his pick of 10 November, as that note records it). The page says so in the chapters' words and links Threshold Station.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` and `style-critic` skills; `prose-style.md`; S01E00C10 *Correction Applied*, S01E01C03 *The Character of the Light*, S01E04C02 *A Receipt for It* and S01E06C01 *Rate as Previously Noted*, prose and `canon_facts`; `src/characters/nuala-beirne.md`; `src/lore/lights-board.md`, `threshold-station.md`, `lunasa.md` and `marsh-causeway.md` (the form of the page); `intake-2026-12-25-lights-board.md`, `intake-2026-12-26-marsh-causeway.md` (the form of this note) and `intake-2026-11-18.md`.

By passage, found by search (`grep -i` for *sceir*, *lighthouse*, *the spit*, *Beirne* across `src`, `lib` and `story-bible`): S01E01C04 (Rook-7's line on the register); S01E04C01 (the Station Manager's window, Syra's *lighthouse table*, Delveyne's two lines on the register and the tide tables); S03E01C05 (one sentence); the Season 1 and Episode 4 and 6 indexes; `lib/season-backs/s01.md`; `src/characters/cors-delveyne.md`; `src/glossary/instrument-drift.md` and `record-leaf.md`; `src/journal/the-character-of-the-light.md`; `open-questions.md` at the section named above; `earth-2826.md`, *Ireland and the British Isles* and *The Irish coast that Threshold and the Causeway share* (read so as to publish nothing from it); `character-voices.md`, line 36; `critic-read-2026-11-20-whole-story.md`, row 8; `intake-2026-10-26.md`, *Earth in the present*; `intake-2026-10-27.md`, line 17; `intake-2026-12-13-dropped-seams.md` and `intake-2026-12-14-revealed-by-and-withheld-seams.md`, items 5 and 8; `images.md`, the notes on the four frames of the light.

Searched and found empty: a builder or a build date for the tower; its height; a count of steps; what the spit does at high water; where the one bed is; where the clock stands; how the lamp is lit or turned; who makes the tide tables; a statement that the marsh behind the spit is or is not the Marsh Causeway's; any vessel that steered by the light; any tier gate or `tier=` block in a source chapter; any locked page (`lib/locked-pages.json` is empty).

## What each statement on the page rests on

In page order. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| The station's people call it *the light* and the shore *the shore*, there being one of each | S01E00C10, Beirne's block: *"Its people called the light *the light* and the shore *the shore*, there being one of each"*. **Chosen** as the opening line |
| A working navigational light on Earth, at the end of a shingle spit on the shore below Threshold Station | S01E01C03, first `canon_facts` line (*"a working navigational light"*); S01E00C10, `location:` |
| A whitewashed stone tower; lamp, glass, stair, gauge on the landward steps, clock; each the Board's since long before the first hull | S01E01C03 (*"The tower was whitewashed stone"*); S01E00C10, Beirne's block |
| An attendant keeps it; Nuala Beirne in 2826 and 2827 | S01E00C10 and S01E06C01, `canon_facts` |
| The spit: the better part of a kilometre; water either side; a marsh behind | S01E01C03; S01E00C10 (*"with an eye on the water either side"*, *"The marsh behind the spit"*) |
| A duty clerk told Thorne twice that it does not take a vehicle on a falling tide; everyone walks | S01E01C03, Galahad's block. **Chosen** to say that everyone in the chapters walks |
| The handcart, spring 2827 | S01E06C01, both of the inspector's scenes |
| The walk is made on a falling tide, and the tide sets the length of a visit | **Chosen** (a gathered wording). S01E00C10, S01E01C03, S01E04C02, S01E06C01 |
| Two hours; *an hour and fifty of the falling*; *an hour and forty* | S01E00C10 (*"the falling tide gave him two hours on the spit"*); S01E01C03 and S01E04C02, quoted |
| A caller who stays past it stops the night; one bed | S01E01C03: *"After that you're stopping the night, and there's the one bed."* |
| From the gallery she can tell who has walked it before; a first caller, and one who has been out and back | S01E04C02 and S01E00C10, Beirne's blocks |
| Two callers each found more tower than a picture suggested | S01E01C03 (Galahad) and S01E00C10 (the inspector). **Chosen** to set them side by side. The inspector's *"which was true of all of them"* is left in his block |
| The door faces the land; Thorne's reading of it | S01E01C03 and S01E00C10: *"Its door faced landward."*; Galahad's block, given as his |
| A gallery with a rail, narrowing on the seaward side | S01E01C03, Rook-7's block; S01E00C10 |
| The tower did not sway in the gale | S01E01C03, Galahad's block |
| The glass's low note; down the stair in a gale; in his teeth on a still day; never silent | S01E01C03; S01E00C10, the inspector's block |
| Repointed more than once; the gallery rail signed for; the pointing good at both inspections | S01E06C01 and S01E00C10, the inspector's blocks |
| The gauge on the landward steps; three plates; the lowest under every spring tide | S01E00C10, Beirne's block, in its own terms |
| The sentence on the shore, quoted | S01E00C10, scene 2, Beirne's block, quoted exactly and given as hers. **Chosen** to quote it |
| The ground room; table, sill, mat, tin | S01E00C10 (*"the whitewashed room at the foot of the stair"*); S01E04C02 and S01E06C01, Rook-7's log headers (*"ground room"*); S01E04C02 |
| Callers are told to wipe their feet; Rook-7 did it untold in spring 2827 | S01E04C02; S01E06C01, Rook-7's log |
| The table; Syra's three volumes; Rook-7 imaging the third; a volume being written in does not leave; Thorne's writing | S01E01C03; S01E04C02, prose and first `canon_facts` line |
| The shelf up the stair, quoted; a season later somebody asked | S01E00C10, scene 2, quoted exactly; its description (*"A season before the survey party walks the spit"*) |
| Up the stair: the shelf, the clock, the gallery, the lamp | S01E04C02 (shelf, then *"went on up to the gallery"*); S01E06C01 (*"a sixth up the stair"*); S01E00C10 (*"Lamp: he went up and looked at it and came down"*). **Chosen** to list them and to mark their order absent |
| Rook-7's question on the stair, in the dark | S01E01C03, Rook-7's block. The answer is left to her page |
| The character | S01E00C10, S01E01C03, S01E04C02, S01E06C01 |
| The lamp twice logged lit at dusk | S01E04C02 and S01E06C01, Rook-7's logs |
| Dark twice: a day in the winter of 2824 to 2825; dusk to dusk in spring 2827 | S01E00C10; S01E06C01, first `canon_facts` line and the fitting entry |
| Nothing afloat steers by it; the lamp goes round regardless | S01E00C10, Beirne's block |
| Forty groups, and *Vessels in sight for which it is a navigational aid: none.* | S01E04C02, Rook-7's log, quoted exactly |
| The docks to the north, *like a line drawn on a chart*; three working lights at dusk | S01E00C10 and S01E04C02 |
| The Station Manager's window | S01E04C01, Galahad's block, quoted |
| Thirteen years; the tide tables, on a bad week, and nothing else | S01E00C10; S01E04C01 (Delveyne) |
| Three kinds of weather, and none given for spring 2827 | S01E00C10, S01E01C03, S01E04C02, opening paragraphs; S01E06C01 was searched for a word of weather and has none in its prose |
| Eleven years of incident record; Thorne's question; *Everyone had* | S01E01C03, Galahad's block |
| Two hundred and seventeen years; never lapsed | S01E01C03, Rook-7's log and first `canon_facts` line |
| One way, and grown; no cause; the relation to the forty seconds not established | S01E01C03, third `canon_facts` line; S01E04C02, fourth; as `lights-board.md` has it |
| *"Nothing in this makes the light important..."* | S01E01C03, Syra, quoted exactly |

## Kept clear of

- **The coast.** Not named and not placed. The bearings on the page (the docks to the north, a west wind, a southwest gale, an east wind off the land) are each a chapter's own, and no plan is drawn from them. *Sceir* is not glossed. Nothing from `earth-2826.md` is published: not the reading of the name, not a date for the light, not what the gauge holds.
- **The forty seconds.** Not identified, explained or moved. One clause says the relation is not established, and links Threshold Station.
- **The growth of the corrections.** Stated once, in the `canon_facts`' words, with *No cause is on record*. The season's figures (nine, seven, eight, three, two) are not on the page.
- **The three plates.** As S01E00C10 has them, and no more: no figure, no date and no word in the Archive's voice for what they show. See the first row of *Chosen, not ruled* for the one sentence quoted beside them.
- **The Board's seat, and its other lights.** Nothing is drawn from the watch set at the Board that morning, or from the inspector's two walks on two days in the spring of 2827. The inspectors' *which lights took a boat and which took a walk* is left on the Board's page, and the inspector's *"which was true of all of them"* is left in his block.
- **The clock.** No form, no face, no place beyond *up the stair*.
- **The direction of the corrections.** Not stated, as the chapters and both pages leave it.
- **Beirne's answer on the stair, the margin note, the column, the sheet, the movements, the letters.** All on the two linked pages, and not repeated.
- **Viewpoint judgements.** Rook-7's finding about the standard, Syra's reading of the margin, the inspector's thought at the table and the attendant's forecasts stay in their blocks.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery. No other writer or work is named.

## Marked absent on the page

Who built the tower, and when. Whether the tower is older than the register kept in it. Its height and the number of its steps. What the spit does once the tide has turned. Where the one bed is. Where on the stair the clock stands, and what it looks like. How the lamp is lit and turned. Who makes the tide tables, and why the station sends to the light for them. Whether the marsh behind the spit is the Marsh Causeway's. When a vessel last steered by the light. Anything after the spring of 2827 UCSD.

Not stated and not marked: the name of the coast; what *Sceir* means; whether the attendant lives in the tower; how the Board's signal reaches it; what the stores are; what the three plates measure.

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first seven say something about the world, each in the Archive's voice from a chapter's own words; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| The sentence on the shore | Beirne's sentence from S01E00C10, *"a shore that had been rearranging itself ... a plate at a time"*, is quoted whole after the plates, as hers, with *The chapter gives no date and no figure with it, and this page adds none* | It is the chapter's one sentence on the shore's past, and it is published. The alternative was to leave it in the chapter, as `lights-board.md` does. If it reads as saying more of the plates than he wants a page to say, the cut is the sentence that introduces it, the quotation and the two sentences after it |
| Everyone walks | *everyone the chapters send to the light walks* | Gathered from four chapters. The duty clerk's sentence is given as his |
| The tide sets the visit | The three figures are given with their days, and none is preferred | See seam 1 |
| Thorne's reading of the door | *As Thorne took it, nothing on this coast put a door on the seaward side twice* | It is narration in his block (S01E01C03), not a finding. Given as his |
| What is up the stair | The shelf, the clock, the gallery and the lamp, with their order and the clock's place marked absent | See seam 6 |
| Dark twice | *The chapters have the light dark twice* | The register holds five fittings. The chapters say the lamp was out for two of them, and say nothing of the other three |
| Wiping feet | *Callers are told to wipe their feet*, from one instruction and the attendant's forecast | S01E04C02 |
| Title | *Sceir Light*, without the article | As *Threshold Station* and *Marsh Causeway*, three of the four `location:` lines, and the existing links' text. The Board's page has the article, as *The Navigation Standards Board* does |
| Category and place fields | *Locations*; `galaxy: "Milky Way"`, `system: "Sol System"` | As Threshold Station and the Marsh Causeway. The Atlas lists the page under Sol |
| `locationType` | *Navigational light* | A new value. The record's own phrase: S01E01C03's `canon_facts` have *"a working navigational light"* |
| `era` | *historical* | The register was two hundred and seventeen years old in 2826, which is before about 2750 UCSD. No opening year is computed on the page |
| `known` and `known_note` | *specialist*; known to the Board and to the station's people, who call it the light, and since 2826 to the Survey Corps for what its register holds | From the chapters. The note is under 240 characters |
| `revealed_by` | `s01e00c10` | The first chapter in story order whose prose names the light. No `revised_by`: the page is new |
| `description` | The place, with no event of 2826 or 2827 | It shows under S01E00C10 in *From the Archive* |
| `plain` | The place, its keeper, the walk, the character, the clock and the book, and the survey of 2826 | As the Board's `plain:` line does |
| Tags | Those of the Board's page, with `locations` in place of `institutions` | So the editions that carry the Board and the attendant carry the light. No thread tag and no tier gate |
| The word *light* | *Light* and *attendant* throughout; *lighthouse* and *keeper* nowhere | See seam 10 |
| The boundary | The body does not mention it. The `boundary-zone` tag and the *See also* link follow the Board's page and Beirne's | The page gives no cause |
| Tense | The place in the present; the events of 2826 and 2827 in the past | |
| The order of the page | The spit, the tower, the room and the stair, the light, the shore in sight, why the record comes, what is not held | The way a caller meets it |
| The close of *Why the Record Comes Here* | Syra's three sentences, quoted | They are the chapter's own account of what the place is. Beirne's page paraphrases them |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |
| No image | None, and no prompt | See *Owed* |

## Figures, for Opus to check

No figure is new and no span is computed. Each is copied.

1. **Four** chapters with the light in `location:`: S01E00C10, S01E01C03, S01E04C02, S01E06C01 (counted by search). The page does not give the count.
2. **The better part of a kilometre**: S01E01C03. See seam 4.
3. **Two hours** (late summer 2826, S01E00C10); **an hour and fifty** (early autumn 2826, S01E01C03); **an hour and forty** (mid-winter 2826, S01E04C02).
4. **One** bed: S01E01C03 and S01E04C02.
5. **Three** plates: the datum plate and two older (S01E00C10). **Three** volumes (S01E01C03).
6. **Two** flashes; **fifteen** seconds group to group: all four chapters. **Forty** groups in mid-winter: S01E04C02.
7. **Twice** lit at dusk in Rook-7's logs: S01E04C02 and S01E06C01.
8. **The winter of 2824 to 2825 UCSD**, a day; **the spring of 2827 UCSD**, from one dusk to the next: S01E00C10 and S01E06C01, `canon_facts`.
9. **Thirteen** years for the station in 2826: S01E00C10 and S01E01C03. **Eleven** years of incident record: S01E01C03.
10. **Two hundred and seventeen years**: S01E01C03, Rook-7. Tied on the page to the early autumn of 2826. See seam 12.
11. **Late summer, early autumn and mid-winter 2826; spring 2827**: the chapters' `timestamp:` lines.
12. **Quotations checked by script, character for character, against the six chapter files:** thirteen spans on the page, all found. They are the two block quotations, *the light*, *the shore*, the two tide figures, the shelf, Rook-7's line on vessels, *like a line drawn on a chart*, *the white stub of the light*, the two phrases on the wind and *for once*. The script was shown to fail on a planted error first. The quotations in this note were checked the same way.

## Seams found and not mended

1. **The tide's hours.** The falling tide gives the inspector *"two hours on the spit"* in late summer (S01E00C10), the survey *"an hour and fifty"* in early autumn (S01E01C03) and again on the sixth day in spring (S01E06C01), and *"an hour and forty"* in mid-winter (S01E04C02). In S01E04C02 Beirne also says that of readers from the regional office, *"They'll have an hour and fifty of the falling"*, as if it were standing. Different days and different tides would give different figures, so nothing is wrong. The page gives each figure with its day.
2. **What the tide does to the spit.** No chapter says. S01E01C03 has *"it did not take a vehicle on a falling tide"*, every walk is made on the falling tide, and after it a caller stops the night. Whether the spit covers, and when it can next be walked, is not on any page. Marked absent.
3. **No vehicle, and a handcart.** The spit does not take a vehicle (S01E01C03). In S01E06C01 a crate *"the size of a seaman's chest"* goes down it and another comes up on a handcart. A handcart need not be a vehicle. The page gives both.
4. **How long.** S01E01C03 has *"the better part of a kilometre"*. The inspector has *"a kilometre off"* and *"a kilometre down a spit"* (S01E00C10, S01E06C01), and Thorne *"a kilometre of shingle"* (S01E04C02, S01E06C01). The page uses the first.
5. **When the lamp shows.** The inspector times the character by day, from the shingle and the rail, at both inspections, and Rook-7 counts a hundred and six groups in the late afternoon (S01E01C03). Rook-7 twice logs *"Lamp lit at dusk"*, and the Board's notice runs from dusk to dusk. This is the Board intake's seam 1 and row 8 of the 20 November whole-story read. The page says what Rook-7 logged and gives no rule for when the lamp is lit.
6. **Where the clock stands.** In S01E04C02 the attendant *"went to the clock"* from the table while Thorne *"stood where he was and did not go nearer"*. In S01E06C01 the newest clock is *"a sixth up the stair"*, and the inspector's reason for one clock in a light is an attendant *"on the stair at four in the morning"* who *"reads the face that's in front of her"*. The 19 November reading (a closed housing in the lantern, a matte readout, no dial) is proposed and unpublished. The chapters fix no place and no form. The page says *up the stair* and marks the rest absent. The word *face* is the inspector's and is not on the page.
7. **The steps.** The gauge is on *"the landward steps"*, the plates are *"set into the steps"*, the mid-winter frost is on *"the landward steps"*, and the lowest plate is under water at every spring tide. The filed picture of S01E00C10 has a door *"reached by a few worn stone steps"*. Whether the gauge's steps are the door's is not said. No plan is drawn.
8. **Bearings.** The docks stand *"to the north"* and *"up the shore"*; a west wind is the shore's lightest; an east wind is *"off the land for once"*; the southwest gale arrives *"from the left"* on the way out; the Station Manager's landward window shows the marsh and the end of the spit. They agree as far as they go. The page prints each where it belongs, draws no plan and places no coast.
9. **Which marsh.** There is the marsh behind the spit (S01E00C10), the marsh under the lamp (S01E04C02), and the marsh in the Station Manager's window (S01E04C01). The Marsh Causeway lies in a reed marsh *a short walk down the shore* from the station (`marsh-causeway.md`). No chapter says they are one marsh, and none says they are two. Marked absent.
10. **Light and lighthouse.** The four chapters at the light say *light* and *attendant*. S01E04C01 (Syra's *"a lighthouse table"*, Delveyne's *"the lighthouse register"*), S03E01C05, the Season 1 indexes, `threshold-station.md` and `lunasa.md` say *lighthouse* and *keeper*. It is the Board intake's seam 9. The page uses the Board's word.
11. **The tide tables.** The station's people come down the spit for them (S01E00C10; S01E04C01, Delveyne). The station has its own instruments, as Beirne says. Who makes the tables, and why they are had at the light, is not said. It sits beside the Board intake's seam 4, on where the gauge's figure is written. Marked absent.
12. **Two hundred and seventeen years, three times.** Rook-7 gives the figure in early autumn 2826, in mid-winter and in the spring of 2827 (the Board intake's seam 3). `open-questions.md` derives an opening year of 2609 UCSD from the first, and `earth-2826.md` proposes that the light was lit then. The page computes nothing.
13. **The first attendant.** Beirne's block has *"when the first attendant climbed this stair"*. Syra counts fourteen attendants from the register. Whether the register's first hand was the light's first attendant is not said, so whether the tower is older than its register is marked absent.
14. **The pictures.** The four filed frames give the tower two small deep-set windows, an arched door, an iron rail and a dark-capped lantern (`s01e00c10.jpg`), a flagstone floor and a dark wooden table (`s01e04c02.jpg`). The prose gives a sill, a table, a mat and a tin, and none of those details. `images.md` notes that the two exterior frames differ in the lantern and the steps. The page follows the prose.
15. **Links elsewhere go to a chapter.** `threshold-station.md`, `lunasa.md`, `instrument-drift.md` and `record-leaf.md` link the light's name to S01E01C03, and `lights-board.md`, `nuala-beirne.md` and `cors-delveyne.md` name the light in plain text. None is edited. See *Owed*.

Two older points are settled and are not seams: the inspector walking the spit *"the way everybody walked the spit the first few times"* (`intake-2026-12-13-dropped-seams.md`, item 1) and *"one of them had walked it before"* (`intake-2026-12-14-revealed-by-and-withheld-seams.md`, item 5). The page's paragraph on how the spit is walked rests on both passages and reconciles nothing.

## The two critic passes

- **From the reader's seat** (the `benevolent-critic` first pass, run by the drafter). The page closes nothing the chapters leave open, and no familiar thing on it is used to reassure. It ends its last section on Syra's sentence that the light is ordinary and the shore is not, which is the chapter's own. Debts: none new. The absences are the page's own list.
- **Line by line** (the `style-critic` scan against `src/lore/*.md`). No dash, no denial-then-assertion pair, no hedged simile. Sentence length is at the lore baseline (median 16 words against 17). *Eleven* appears once and is the station's own figure. One repetition was varied (*does not leave*), and one general claim about the stair (*it is dark*) was narrowed to the occasion the chapter gives.

## Owed

- **An image.** The page carries none. Under the rule that every page carries an image it is pending, and it is Opus's. No picture is generated and no prompt is written here. `chapters/s01e00c10.jpg` is the light at dusk and is already borrowed by Beirne's page; `chapters/s01e01c03.jpg` is the spit in the gale. Seams 7 and 14 bear on any new picture.
- **Links to the page.** No other page links it yet. The four links that name the light (seam 15) could be re-pointed from S01E01C03 to the page, as five were for the Marsh Causeway, and the three plain-text mentions linked. Each is a mechanical edit to a published page, left for Opus because the brief allowed none.
- **The chapters' `related:` lists** do not name the new page, since no chapter is edited. *From the Archive* will show it under S01E00C10 through `revealed_by`; *In the chapters* on the page will show the chapters it cites.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/sceir-light.md` (new).
- `story-bible/intake-2026-12-29-sceir-light.md` (this note).
- `changelog.d/2026-12-29-sceir-light.md`.
