# Intake, 26 December 2026: the Marsh Causeway, a location page

No question is put to him here, so `open-questions.md` gains no entry. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/marsh-causeway.md`, titled *Marsh Causeway*: the old causeway down the shore from Threshold Station, its outpost and its grove of seven dryadic trees. Nine Season 1 chapters carry it in their `location:` line, eleven more chapters name it, and until now it had only a section on `src/lore/boundary-zones.md`. The page gathers what the chapters and the published pages say. **It invents no person, date, figure, custom or mechanism.** Where it says in the Archive's voice something that a chapter gives in one character's block, or joins two published statements, the statement is listed below as chosen. No chapter is edited, no `canon_facts` change, no image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from another session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim:

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

His words and the reading taken from them are in `intake-2026-12-15-new-material.md`. It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a daily-fill choice under that direction. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what a reader of Season 1 already knows.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` skill; S01E02C00, S01E02C01, S01E02C02, S01E02C03, S01E03C01, S01E03C02, S01E03C03, S01E03C05, S01E03C06 and S01E05C01, prose and `canon_facts`; `src/lore/boundary-zones.md`, `dryadic-trees.md`, `threshold-station.md`, `lights-board.md` and `halyard-station.md`; the three timeline entries (`year-0-causeway-convergence.md`, `year-minus-3-aldera-reaches-causeway.md`, `year-minus-3-elvira-arrives.md`); the pages of Elvira, Aldera and Galahad Thorne; `intake-2026-12-15-new-material.md`; the Halyard Station and Passage oversight intakes (the model for this note); `lib/first-naming.js`, `lib/known-in-story.js`, `lib/atlas.js`.

By passage, found by search (`git grep -i` for *causeway*, *sub-station*, *outpost*, *grove*, *dryadic*): S01E00C00 to S01E00C03 (front matter, and Nessa's two blocks in S01E00C03), S01E02C05 (Elvira's block), S01E04C01 and S01E06C01 (Rook-7's lists), S01E00C10 and S01E04C02 (the marsh behind the spit), S05E06C01, S05E06C02, S07E01C03; the Season 1 season and episode indexes; `dun-ri.md`, `fellowship-of-light.md`, `rivers-old-lakes-young.md`, `coasts-and-other-edges.md`, `umbral-moon.md`, `year-zero.md`, `quantum-space-harmonics.md`, `physics-comparison.md`, `predatory-entities.md`, `meta-dimensional-beings.md`, `mathematics-of-the-etheric-layer.md`, `planets/tir-na-nog.md`, `planets/corryn.md`; the glossary's *Boundary Zone* and *Obligers*; the Atlas index; the pages of Nessa and Maren Halloran; the Codex papers *Nothing Crossed* (to *The Causeway Form*) and *On Withdrawing the Predatory-Entity Classification* (the causeway paragraph); the canonical guide's *Etheric* name rule; `open-questions.md` at *Threshold Station's siting*, *Dún Rí and the fifth island* and the two notes on the river abbey; `intake-2026-09-27.md`, *An inconsistency noticed, not changed*; `earth-2826.md`, the paragraph *The Marsh Causeway fits* (read so as to leave it out); `images.md`, the notes on the causeway frames; `prose-style.md`, its scope notes.

Searched and found empty: a builder or a build date for the causeway; what it joined or where it led; a name for the village; a name for the earlier keeper, or a pronoun; a statement of whose post the outpost is; any tier gate or `tier=` block in a source chapter; any locked page (`lib/locked-pages.json` is empty).

The brief named `src/lore/passage-oversight.md` as a model. No file has that name; `src/lore/eden-passage-oversight.md` was read for its front matter and opening, and its intake in full.

## What each statement on the page rests on

In page order. *Record* means a chapter or a published page states it. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| For three years the outpost and the station each kept a record of the same boundary, and nobody had realised that both existed | **Chosen** (the opening line). `year-minus-3-elvira-arrives.md`: *"no one has yet realised both exist"*; `year-zero.md` |
| An old stone causeway in a reed marsh, a short walk down the shore from Threshold Station | **Chosen** (a gathered wording). `boundary-zones.md`: *"the causeway lies a short walk down the same boundary-proximate coast"*; *the old causeway*, *the causeway stones*, *old stonework*, *the reeds* throughout Season 1 |
| The station is a shore station on Earth, and the causeway lies on the same coast | **Chosen** (two published statements joined). `threshold-station.md`: *"is a shore station on Earth"*, *"a short walk down the same shore"*. No page says *on Earth* of the causeway itself |
| One small outpost; a grove of seven dryadic trees; the causeway built around them, with a gap in the stonework | S01E03C03 (*"smaller than it had any right to be"*); S01E02C02 (*"Seven of them"*, *"the causeway was built around it. They left a gap."*, *"the gap in the old stonework"*). **Chosen** to say the second in the Archive's voice: it is Elvira's line and Galahad's look |
| A boundary site; the only two such places in the Solar System that can be stood on | `boundary-zones.md`; `threshold-station.md`: *"the only other boundary in the Solar System that can be stood on"* |
| Type II oscillatory at the outpost; the Interval narrow | S01E02C00, Elvira's block; her page. **Chosen** to say it in the Archive's voice |
| The membrane on the far side is not named | `threshold-station.md`, `umbral-moon.md`, `planets/corryn.md` |
| The marsh flat and wet; its colours in early winter 2826 and late winter 2827 | `rivers-old-lakes-young.md`; S01E03C06 and S01E05C01, opening paragraphs |
| The station's lights on the horizon, coming on in the same order every night | S01E02C01, S01E03C03 |
| Three figures for the distance | S01E02C02 and S01E03C02 (Rook-7, 1.3 kilometres, grove to hull section); S01E03C01 (*"a station a kilometre and a half away"*); S01E05C01 (*"a little over a kilometre of wet stone"*, *"the better part of half an hour"*) |
| Old, broken, ruins; and walked | The title of S01E02C01, its description and fifth `canon_facts` line; S01E03C01, S01E03C06, S01E05C01 |
| The old post and its light | S01E03C05, Elvira's block |
| The ruins older than the present survey by more than a century; Thorne's account | S01E02C01, fifth `canon_facts` line and Galahad's block |
| The folk, the village, *a Court thing*, the Enchantress | S01E02C01 (second `canon_facts` line), S01E02C05, S01E02C00 (*"the village"*); Elvira's page, `aliases:` |
| *Sub-station Outpost*; the low door set into the chalk, the rail; the north wall of chalk with flint; window, stove, composite table, shelf | The `location:` lines; S01E05C01; S01E03C06; S01E03C02 (*"the outpost stove"*); S01E03C05 |
| Chalk in jars, thread on a rack, four vessels with notes | S01E03C03, Galahad's block |
| Eleven volumes, what they hold, the hand, the last page; eleven dreams | S01E03C05 (both blocks); S01E02C00 |
| The doctrine on a dream at a thin place | S01E02C00, quoted; its third `canon_facts` line |
| The earlier keeper gone by deep winter 2822; the log's one entry | `year-minus-3-aldera-reaches-causeway.md`; `year-minus-3-elvira-arrives.md`, quoted |
| Elvira arrived early spring 2823, from Dún Rí; hers by function; two structures in her first month | The same entry; `dun-ri.md`; her page |
| Aldera there first, deep winter 2822; now the agency's field observer; the rail | Her timeline entry and her page |
| Nessa's heading | S01E00C03: *"south and west"*, *"past the river mouth"*; its third `canon_facts` line |
| Aldera left the same household; neither has connected the outpost to it | Aldera's page, last sentence; her timeline entry |
| The kit, the channel, the survey file's line; not part of the survey network; no formal reports | S01E05C01 (Iona's and Elvira's blocks); `year-minus-3-elvira-arrives.md` |
| No clock good enough until 2826; the field chronometer, the niche, station time, cited to the second | S01E03C05 (Syra); S01E03C06, fifth `canon_facts` line; S01E04C01 and S01E06C01 (Rook-7) |
| Seven trees on a Templatic fault line; bark the colour of bone; the largest at the centre | `dryadic-trees.md`, *Known Locations*; S01E02C02 |
| Older than the causeway by an estimated three centuries; the oldest report two hundred and forty years | `dryadic-trees.md`; S01E02C02, fourth `canon_facts` line and Elvira's line |
| *"You do not build a causeway around seven trees..."* | S01E02C02, Elvira, quoted exactly |
| The root overlap, about two metres deep; the fold caught on the overlap | S01E03C02, Elvira's block |
| Leaf lag 0.22 seconds over three nights, then 0.19 | S01E02C02, S01E03C02 (Rook-7; second `canon_facts` line) |
| The supervisor's advice, seven years before 2826, never written down | S01E02C02, Galahad's block, quoted |
| *were not friendly before and they are not friendly now*; field discipline | S01E03C02, Aldera, quoted |
| The bulletin under Marsh Causeway flora; the Archive's match against two Union entries; a marker match | S05E06C01 (Shepherd's block); S05E06C02; `dryadic-trees.md`, whose last sentence is repeated |
| Two causes | `dryadic-trees.md`, *A worked case, and its limit* |
| The loop: three years of circles, no error of technique, the oscillation, the residue, kept by people | S01E03C01, first and second `canon_facts` lines and Aldera's log; S01E03C02 (*"Chalk, thread, and water"*) |
| The anchor, held for centuries | S01E02C02 (Elvira); S01E03C02 (*"it had held there for centuries"*); S01E03C03 (*"a centuries-old anchor"*) |
| The third circle of the month at dusk; two nights later; three traces at 3:7 | S01E02C01; S01E02C02; S01E02C03 and `boundary-zones.md` |
| The loop ended first; it did not touch the anchor | S01E03C01, second `canon_facts` line |
| The release: the same circle, the figure read aloud, 04:41:07 local, one sampling interval, the wind absent all night and then back | S01E03C02. Thorne's *"in the way it was always absent here"* is left in his block; see seam 18 |
| *"The first was clarity. The second was craft..."* | S01E03C02, Aldera, quoted exactly |
| Signature and residue absent; rooting unchanged; whether it rejoined not established | S01E03C02, first and fifth `canon_facts` lines |
| The forty seconds unmoved; the model withdrawn; the coupling stands; no conclusion drawn | S01E03C02, third `canon_facts` line; `threshold-station.md`; `dryadic-trees.md`. **Chosen** wording for the last two sentences |
| *That should have been harder. Find out why it wasn't.* | S01E03C02, quoted |
| Older filings; withdrawn in 2832; nothing was feeding; *no presence in the causeway sector* | `dryadic-trees.md` (*"Older filings read a held fold as something using the grove, an entity anchored to it."*); `predatory-entities.md`; S01E03C01, first `canon_facts` line and Aldera's log |
| The finding handed over in person; its three destinations; the kit replaced; the gloves on the nail | S01E05C01, second to fourth `canon_facts` lines |
| A circle half reset; later logs' closing sentences | S01E03C01; S01E03C06 and S01E05C01, quoted |
| Rook-7's two open items, spring 2827 | S01E06C01, items 4 and 5 |
| The Gravimetry Desk's gravimeter | Maren Halloran's page, *Known History*. **Chosen** to say it in the Archive's voice |
| *"The assignment is the causeway. The causeway has not been classified."* | S01E05C01, Aldera, quoted exactly |
| Nessa's season at the causeway | S01E00C03, her block |
| Whether the arrivals are more than coincidence | `year-zero.md`, its own sentence |

## Kept clear of

- **Who built it, and when.** The proposal in `earth-2826.md` (*The Marsh Causeway fits*, marked *Proposed*) is left out whole. The page gives only the three published bounds and computes nothing from them.
- **Ireland.** No published page puts Threshold Station or the causeway on a named coast. The page says *on Earth* and no more.
- **Where Dún Rí and the river abbey stand.** The page says that Elvira came from Dún Rí and links its page. It gives no geography between the house and the causeway beyond Nessa's own words, and nothing of the fifth island.
- **Elvira's kind.** The page neither states it nor denies it. See *A note on the brief*, below.
- **Elvira and Thorne.** Nothing of the meeting of 2806, the phrase, the test or the word by the gate. No romance is asserted or hinted.
- **What stands across the Interval.** The neighbour membrane is marked as not named. The Codex's *Causeway Form* is not described: the page says only that the desk keeps an instrument there and where its paper is filed.
- **What fed on whom.** The page says what `dryadic-trees.md`, `predatory-entities.md` and S01E03C01 already say: an older classification is withdrawn, and nothing was feeding. No withdrawn class is named in the Archive's voice. *A Court thing* and *the Enchantress* are given as the folk's words.
- **Why it was not harder.** Elvira's line is quoted and the question marked absent. Nothing is offered as a reason.
- **What was released, and where it went.** Marked absent, in Rook-7's and the chapter's own terms.
- **The forty seconds.** Unmoved and unidentified. The Sceir Light, its register and the growth of its corrections are not on this page at all.
- **The earlier keeper.** No name, no pronoun (the page uses *they*), no reason for leaving. Nessa's *exhausted woman* is not identified with the earlier keeper or with anyone.
- **Dryads.** `dryadic-trees.md` says that figures are reported at some groves. The page says nothing of whether any is reported at this one.
- **Viewpoint judgements.** Rook-7's reading that the grove *radiates*, Syra's reading at the table, the content of the dream, and Thorne's reasons are left in their blocks.
- **Day counts.** The page says *two nights later* (S01E02C02's own clause) and *a later night*, and counts no other day.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery.

## Marked absent on the page

Who built the causeway, and when. What it joined, where it led, and which part is broken. Whether anyone told the builders to leave the trees, and what they were told. The village's name. Whose outpost it is, and of what it is a sub-station. The earlier keeper's name, tenure and reason for leaving, and why the last book stops. What happened at the outpost between the two keepers. What the two structures of Elvira's first month were. Why the post stands in its own light. How long the fold was held, as a figure. Why the release held on the first attempt. Where what was released went. Why the leaf lag moved. Which membrane lies on the far side. Who Nessa's woman was, and when. Whether the arrivals are more than coincidence.

Not stated and not marked: whether Dryad figures are reported at the grove; what *Court* refers to; how Aldera travelled from Carraig Bán; what the station's channel to the outpost is; whether the outpost has more than one room.

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first fifteen say something about the world, each derived from a chapter or a published page; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| On Earth | The causeway is on Earth, on the station's coast | Joined from `threshold-station.md` and `boundary-zones.md`. No page says it of the causeway directly |
| Built around the grove | Said in the Archive's voice | It is Elvira's line (S01E02C02). `dryadic-trees.md` says only that the grove is older |
| Type II at the outpost | Said in the Archive's voice | Elvira's block (S01E02C00) and her page |
| People live near it | From *the folk around the causeway* and *the village* | No settlement is described |
| *The record files that name as a misclassification* | Of *the Enchantress* | From her page's `aliases:` line |
| Broken, and walked | The chapters' two pictures of the causeway set side by side, with *which part is broken* marked absent | See seam 4 |
| Three figures that do not measure the same thing | The three distances are set side by side and none is preferred | See seam 1 |
| The station's channel reaches the outpost | From Dr. Vale's thought that the finding could have gone out on the channel | Generalised from one sentence |
| Her post is the rail | Of Aldera | Her page (*"a rail on a causeway outpost"*) and two scenes |
| *The outpost's standing is given in pieces* | The kit, the channel and the file's line set against *not formally integrated* | The page decides nothing. See seam 8 |
| Held for centuries, by two accounts | Elvira's and Aldera's words, with *No page gives a figure* | Neither is a measurement |
| The field advice was never put in writing | Said in the Archive's voice | Galahad's block (S01E02C02) |
| The bulletin | By 2831 the grove's markers had gone out in a Survey Corps bulletin | Shepherd's block (S05E06C01) |
| The coupling and the withdrawn model | *The 3:7 coupling stands as measured. The record draws no conclusion from the one about the other.* | A wording for what `dryadic-trees.md` already declines. See seam 11 |
| The Gravimetry Desk | The desk has kept a gravimeter at the causeway since the fieldwork of 2826, said in the Archive's voice | From a character page. What the desk reads is left to its Codex paper |
| Title | *Marsh Causeway*, without the article | As *Threshold Station*, the chapters' `location:` lines and the section heading on `boundary-zones.md`. The existing links' text is *Marsh Causeway* |
| Category and place fields | *Locations*; `galaxy: "Milky Way"`, `system: "Sol System"` | As Threshold Station. The Atlas now lists the page under Sol; see *Owed* |
| `locationType` | *Boundary site* | A new value. The record's own phrase: `coasts-and-other-edges.md` has *a boundary site called a Causeway* |
| `era` | *historical* | The oldest report on the grove is two hundred and forty years old in 2826, which is before about 2750 UCSD |
| `known` and `known_note` | *specialist*; held by the Survey Corps at the station and the outpost's keeper, and the folk nearby know the place and have their own word for its trouble | From the chapters. The note is under 240 characters |
| `revealed_by` | `s01e00c03` | The first chapter in story order whose prose names a marsh causeway (Nessa's heading). The first chapter set there is S01E02C00. `revelation-ledger.js --check` raised no warning. No `revised_by`: the page is new |
| `description` | What the place is, with no event of 2826 or 2827 | It shows under S01E00C03 in *From the Archive*, which is set in 2822 |
| `plain` | The place, its two residents, the grove, the release of 2826 and the absences | It names Elvira and Aldera and says nothing of Elvira's kind |
| Tags | `marsh-causeway`, `causeway`, `boundary`, `boundary-zone`, `threshold-station`, `dryadic-trees`, `grove`, `outpost`, `survey-corps`, `earth`, `sol-system`, `locations` | No thread tag, as on Threshold Station's page, and no `undercover-pets.com`. No tier gate is touched |
| Tense | The place in the present; the events of 2826 and 2827 in the past | |
| The opening line | The two records | The Archive opens on a dry line. It passes no judgement on either |
| The order of the page | The place, the shore and the stones, the outpost, the grove, the loop and the anchor, since, what is not held | |
| *Templatic* | In the Archive's own voice; *Etheric* nowhere on the page | The name rule of 24 December 2026. No quotation on the page contains the word |
| *They* | For the earlier keeper | No source gives a pronoun |
| Links re-pointed | Five links whose text is *Marsh Causeway* | See *Where it lands* |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |
| No image | None, and no prompt | See *Owed* |

## A note on the brief

The brief for this page said that Elvira's kind is authorial intent only and is never stated on a page. `CLAUDE.md` still carries a sentence to that effect under *A singular exception stays singular*. Main has since published it: S01E03C06 and S01E05C01 state her kind in their `canon_facts`, and her page carries it in `species:`. The page here was written to hold under either reading. It tells the two outpost events as events (the clock seated, the finding handed over and directed to three records, the kit replaced, the gloves hung), links both chapters and her page, and says *What it found is on her own page*. It does not say *kind not established*, which would now contradict the chapters. Whether one sentence should state her kind on this page is Opus's call; nothing else on the page depends on it.

## Figures, for Opus to check

No figure is new. One span is computed, for a front-matter field only (item 12).

1. **2822**, deep winter (Aldera's arrival, and the earlier keeper gone by then); **2823**, early spring (Elvira's arrival): the two timeline entries, `timestamp:` and body.
2. **Three years** of the two records, of circles and of the sealed kit: `year-zero.md`, S01E03C01, S01E05C01 fourth `canon_facts` line.
3. **Seven** trees; **three centuries**; **two hundred and forty years**; a **century** for the largest tree: S01E02C02, `dryadic-trees.md`.
4. **More than a century** for the ruins before the present survey: S01E02C01, fifth `canon_facts` line (*"over a century"*).
5. **1.3 kilometres**; **a kilometre and a half**; **a little over a kilometre**, **the better part of half an hour**: S01E02C02, S01E03C01, S01E05C01.
6. **Eleven** volumes and **eleven** dreams; **four** vessels: S01E03C05, S01E02C00, S01E03C03.
7. **0.22** and **0.19** seconds; **three nights**; **0.03**: S01E02C02, S01E03C02 (the difference is Rook-7's own figure).
8. **Seven years** before 2826 for Thorne's attachment: S01E02C02 (*"seven years ago"*), set in late autumn 2826.
9. **04:41:07 local**; **two metres**; **two nights** after the failed circle; the **third** circle of the month: S01E03C02, S01E02C02, S01E02C01.
10. **3:7**: S01E02C01, S01E02C03, `boundary-zones.md`.
11. **2826**, early winter (the chronometer); **2827**, late winter (the finding) and spring (Rook-7's list); **2831** (the bulletin *by* then; S05E06C01 says *"eighteen months ago"* in the early autumn of 2831, and the page does not compute the date); **2832** (the classification withdrawn): the chapters' `timestamp:` lines and `predatory-entities.md`.
12. `era: historical` rests on 2826 less 240, which is 2586 UCSD and before 2750.
13. **Quotations and relied-on wording checked by script, character for character, against the source files:** ninety-one spans, all found. They include the thirteen quoted spans on the page.

## Seams found and not mended

1. **How far.** Rook-7 has the grove *"approximately 1.3 kilometres"* from the station's boundary-side hull section (S01E02C02, repeated in S01E03C02). Elvira reads of *"a station a kilometre and a half away"* (S01E03C01). Dr. Vale crosses *"a little over a kilometre of wet stone"* from the first stone to the outpost in *"the better part of half an hour"* (S01E05C01). The lore pages have *a short walk*. Thorne *"arrived within twelve minutes of the failure"* (S01E02C01). The page gives the three figures with what each measures.
2. **Where things stand on the causeway.** Aldera is *"on the rail at the end of the stones"* (S01E03C03) and the rail is *beside the door* (S01E05C01). An old post is *"at the end of the causeway"* (S01E03C05). Thorne leaves the outpost *"along the causeway ... past the root plate"* (S01E03C03), so the grove lies on the way to the station. The causeway is *"built around"* the grove (S01E02C02) and *laid across* the fault line (S01E03C02). The circles are at *the edge of the causeway stones* and at *the ruins*. No plan follows from these, and the page draws none.
3. **How old.** The grove is about three centuries older than the causeway. Elvira's oldest report on the grove is two hundred and forty years old. The ruins predate the present survey by over a century. Elvira and Aldera say the fold was held *for centuries*. `earth-2826.md` proposes an origin and is unruled. The page gives the bounds and no build date.
4. **Broken, and walked.** The causeway is *broken* and its stonework *ruins*, and five chapters walk it between the station and the outpost (S01E03C01, C03, C05, C06 and S01E05C01). Which part is broken is marked absent.
5. **Chalk or stone.** The prose has a door *"set into the chalk"* and a north wall of chalk with flint (S01E05C01, S01E03C06). The filed pictures and their `image_alt` lines show a *stone room* and a *small stone outpost*, and `images.md` marks the outside as guessed. The page follows the prose.
6. **Three years.** Aldera says *three years* of watching in the late autumn of 2826; her timeline entry puts her arrival in the deep winter of 2822. S01E05C01 has the kit sealed *"through Elvira's three years"* in the late winter of 2827, nearly four after the early spring of 2823. Aldera reaches the causeway *"months after"* leaving Dún Rí in the late autumn of 2822, in a *deep winter* that is still 2822; that rests on where the UCSD year turns, which the gaps checklist records as unsettled.
7. **Nessa's woman.** In the late autumn of 2822 Nessa says, in the present tense, *"There's someone at a marsh causeway ... She isn't managing it."* By the deep winter of 2822 the earlier keeper has already gone, and Elvira arrives in the spring. Nessa's own block puts her season there *"decades back"*, which is long for a cat's count. The page says *long before* and identifies nobody.
8. **Whose outpost.** `year-minus-3-elvira-arrives.md` has the outpost *"not formally integrated into the station survey network"* and Elvira filing no formal reports. S01E05C01 has a station-issue kit of the *sub-station pattern*, a channel carrying tide warnings and stores notices, and a line for the outpost in the survey file older than the present survey. S01E03C03's handover sheet sends queries on the causeway file *to the station desk*. The page sets them side by side.
9. **The log and the books.** The timeline entry says *"The outpost log contains a single entry"*. The outpost holds eleven volumes of the earlier keeper's books. The page writes *one entry on it*, of the handover.
10. **The circle after the loop.** S01E03C01 has *"the first evening in three years on which no working will be discharged into this ground"*. S01E03C06 and S01E05C01 end Aldera's logs on *"The circle is reset for the night. It will fail correctly."* The page gives both, as Aldera logged them, and reconciles nothing. S01E03C01 gives one evening and does not say that the circles stopped.
11. **The coupling and the model.** S01E02C03's fifth `canon_facts` line files grove and clock as *"two expressions of one coupled coherence problem"*, and `boundary-zones.md` says *"one problem replaces two"*. S01E03C02 withdraws the two-source model and leaves the grove's part undecided. `threshold-station.md` still lists the 3:7 coupling among the shore's readings. The page states the coupling, the withdrawal and that no conclusion is drawn.
12. **What moved the substrate.** S01E03C01's `canon_facts` have *the boundary's own oscillation* shift it. The Codex paper on the withdrawn classification has *"the static fold pulled the substrate"*. The paper is its author's. The page uses the chapter.
13. **The third circle.** `year-0-causeway-convergence.md` has *"Elvira's third ritual attempt at the Marsh Causeway"*. S01E02C01 has the *third failure in the month*, after three years of them. The page uses the chapter.
14. **The Causeway Form.** *Nothing Crossed* (Codex) keeps a live gravimetric file at the causeway. Aldera's log has *"no presence in the causeway sector"*. A Membrane Shadow is an imprint from the far side and the paper's own rule is that nothing crosses, so the two need not disagree. No chapter shows the desk's gravimeter at the outpost.
15. **Which world's marsh.** `rivers-old-lakes-young.md` follows *"Tír na nÓg's lowlands do this at scale"* with *"The Marsh Causeway sits in exactly such country"*, and calls it *"one of the record's two great boundary sites"*. Read strictly it places nothing on Tír na nÓg; read quickly it does. The link is re-pointed and the sentence is untouched.
16. **Two sites.** `boundary-zones.md` has *"the two sites on the books"*. `umbral-moon.md` and `planets/corryn.md` each document a flexure elsewhere. The page takes only `threshold-station.md`'s *"that can be stood on"*.
17. **Three nights.** In S01E03C03 Aldera has the question asked *"Three nights ago"* and the anchor broken *"before dawn yesterday"*. By the chain as I read it (the question on the evening of the debrief day, the release the next morning before dawn), the question is two nights back. This may be my miscount; the chain was checked on 1 December (`open-questions.md`, the placing clause for S01E02C02). The page counts neither.
18. **Wind and lag.** The grove's leaves move a fraction of a second behind the wind (`dryadic-trees.md`), and Rook-7 holds 0.22 seconds *"across three nights of observation"*. On those nights the wind *"had died when they entered the clearing"* (S01E02C02), the canopy moved *"Not with the wind"*, and the wind was *"absent all night in the way it was always absent here"* (S01E03C02). What the lag was measured against on a windless night is not said. The page gives the lag and says only that the wind had been absent that night and came back.
19. **How many chapters.** The brief counted seven chapters located at the causeway. Nine carry it in `location:`: S01E02C00 to C02, S01E03C01, C02, C03, C05 and C06, and S01E05C01.

## Owed

- **An image.** The page carries none. Under the rule that every page carries an image it is pending, and it is Opus's. `lore/dryadic-grove-by-day.jpg` is the grove's own page's picture. No prompt is written here. Seam 5 bears on any picture of the outpost.
- **The Atlas.** `src/atlas/index.md` says, under Sol, *"referenced but not yet individually documented: Earth, the Belt, and the Marsh Causeway."* The page now appears there as a card, and the sentence is stale. It is a mechanical fix on a published page, left for Opus because the brief allowed no edit beyond the links.
- **`boundary-zones.md`.** Its section *Threshold Station and Marsh Causeway* names the causeway in plain text and does not point at the new page. Not edited.
- **Three links left as they are.** `threshold-station.md` line 33 (*Causeway's*), `nothing-crossed.md` line 33 (*Causeway*) and `planets/corryn.md` line 33 (*Threshold Station and the Marsh Causeway*) still go to `boundary-zones`. Their text is not *Marsh Causeway*, and the last means the pair of sites.
- **Unlinked mentions** on the pages of Elvira, Aldera, Nessa and Galahad Thorne, on `year-zero.md`, the glossary's *Boundary Zone* and the three timeline entries. None is edited.
- **The chapters' `related:` lists** do not name the new page, since no chapter is edited. *From the Archive* will show it under S01E00C03 through `revealed_by`; *In the chapters* on the page will show the chapters it cites.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/marsh-causeway.md` (new).
- `src/lore/threshold-station.md` (line 21), `src/lore/dun-ri.md`, `src/lore/fellowship-of-light.md`, `src/lore/planets/tir-na-nog.md`, `src/lore/rivers-old-lakes-young.md`: in each, the one link whose text is *Marsh Causeway* now goes to the new page in place of `boundary-zones`. Each sentence means the place. Nothing else on those pages is changed, and none is locked.
- `changelog.d/2026-12-26-marsh-causeway.md`.

## Opus review, 26 December 2026

Read against the chapters before merging. Every quotation was matched to its source by script. Three changes, each a clarification:

- *"the only two such places in the Solar System that can be stood on"* became *"the two such sites the record has on its books"*. `boundary-zones.md` says the two on the books *"are not the two that exist"*.
- Elvira's kind is stated once, in *Since*. It is published canon (S01E03C06, S01E05C01 and her page), so withholding it here would hide what the record already files. Any line above that says the page leaves it unstated is superseded by this.
- `src/atlas/index.md` no longer lists the causeway as not yet documented.
