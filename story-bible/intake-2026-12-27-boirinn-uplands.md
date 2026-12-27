# Intake, 27 December 2026: the Boirinn Uplands, a location page

No question is put to him here, so `open-questions.md` gains no entry. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/boirinn-uplands.md`, titled *Boirinn Uplands*: the grazing district of Tír na nÓg where the Shepherd holding stands. Until now the district had a section on `src/lore/planets/tir-na-nog.md` and a paragraph on `src/lore/dryadic-trees.md`. The page gathers what the published, ungated chapters and pages say of the district up to the early autumn of 2831 UCSD. **It invents no person, date, figure, custom or mechanism, and it coins no word and no Irish.** Where it says in the Archive's voice something a chapter gives in one character's block, or joins two published statements, the statement is listed below as chosen. No chapter is edited, no `canon_facts` change, no image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from another session, with nobody available to answer questions. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim:

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

His words and the reading taken from them are in `intake-2026-12-15-new-material.md`. It is a standing direction, and not a ruling on the page below. He has not seen the page. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, it moves nothing, it closes no shadow and gives no remedy, and it holds what a reader of Season 5 already knows.

His rulings on the world were read first and are kept: `intake-2026-12-17-tir-na-nog-unprotected.md` (no terraforming anywhere, the whole world as found, ground poor for crops worked as it is) and `intake-2026-11-02.md` (Earth grass on native ground; Earth's animals take no interest in native life). The page restates both and adds nothing to either. Tír na nÓg stays the only world naturally fit for an unprotected human.

**No ruling says this place should have no page.** `open-questions.md` and every intake that names Boirinn were searched for one before anything was drafted.

## The tier decision

**The page is ungated, at the general tier, and it stops at the early autumn of 2831 UCSD.**

- Every source it rests on is ungated. The four chapters are in Seasons 1 and 5, which belong to the `tissadelle-arc` thread, and that thread carries no `tier` in `lib/storyline-threads.js`. None of the four has a `tier=` block. The lore and character pages carry no tag of a gated thread.
- It gives away no later turn. Nothing on it comes from Season 6, 7 or 15, and it cites and links only Season 1 and Season 5 chapters, so the derived *In the chapters* block cannot list a later one. It does not say what becomes of Tissadelle Shepherd at Dock Seven or after, and it does not mention the interior that keeps a hill of this name.
- An honest ungated page could be written without those sources, so the page was not gated.

The page has no thread tag, no `church-space` family tag and no `undercover-pets.com` tag. No tier gate is touched.

## What was read

In full: `CLAUDE.md`; the `narrative-prose`, `language-design` and `style-critic` skills; S05E05C01, S05E06C01 and S05E06C02, prose and `canon_facts`; `src/lore/planets/tir-na-nog.md`; `src/lore/marsh-causeway.md` and its intake (the model for this note); the pages of Órla Shepherd, Sorcha Shepherd and Sorcha Nic Dhiarmada; `intake-2026-12-17-tir-na-nog-unprotected.md`; `lib/storyline-threads.js`, `lib/first-naming.js`, `lib/known-in-story.js`, `lib/atlas.js`, `story-bible/known-in-story.md`.

By passage, found by search for *Boirinn*, *Uplands*, *holding*, *croft*, *Hollow*, *townland*, *Highland Guard*: S01E00C06 (the last paragraph of Shepherd's block); `src/lore/dryadic-trees.md` (the opening, *Known Locations* and the Boirinn paragraph); `src/lore/celtic-union-of-planets.md` (the dates, the flag, the Highland Guard, the escort); the pages of Tissadelle Shepherd and Catherine Galen; `src/lore/halyard-station.md` (front matter and opening); `open-questions.md`, `ecology-design.md`, `civilian-dress.md`, `uniforms-and-insignia.md`, `images.md` and `image-prompts.md` at their Boirinn lines; the intakes of 27 August, 18 and 21 September, 6 October, 2 November and 27 November (S15E05 and S15E07).

Read only to know what to leave out, and to check that the page contradicts nothing in them: the eighteen Season 6, 7 and 15 chapters that name Boirinn, by their `location:` and `timestamp:` lines, the opening of S06E01C01, and every passage a search turned up for *Boirinn*, *Uplands*, *Hollow*, *croft*, *townland*, *register*, *six generations* and the features of the hill. `tissadelle-arc-s6-7.md`, `scene-draft-expulsion-parting.md` and `scene-draft-terminus-farewell.md` were not opened.

Searched and found empty: a second named family or holding; a name for the townland; a distance between the gate, the council house and the holding; a horse on the Shepherd holding; a material for the house in any chapter's prose; a landfall year for Tír na nÓg or a charter year for the Union on the pages read; a maker or a date for the Hollow's rule; any locked page (`lib/locked-pages.json` is empty).

## What each statement on the page rests on

In page order. *Record* means a chapter or a published page states it. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| A district in outline and one holding in detail | **Chosen** (the opening line) |
| Stony grazing country inland from the coasts; named Boirinn, an old word for a rocky place, kept because nothing else fit | `planets/tir-na-nog.md`, *The Boirinn Uplands* |
| Cooperative flock-holdings worked by the same handful of families for generations | The same section |
| The Shepherd holding, where Tissadelle Shepherd was born and raised | Her page, *Home Ground* |
| The detail is from a few days in the early autumn of 2831 UCSD | The `timestamp:` lines of S05E05C01 and S05E06C01 |
| Lichen, low native trees bent and silvered, rust-red ground cover, conifer stands, winter mist | `planets/tir-na-nog.md` |
| Winter rain through narrow rock chutes; the falls heard before they are seen | The same |
| No terraforming; the whole world compatible as it stood; too stony and too wet for row crops | The same page, second paragraph and the Boirinn section; the ruling of 17 December 2026 |
| Wet stone, cut gorse, the pale lowland flowers gone to seed | S05E06C01, Shepherd's block. **Chosen** to give it as *one account* |
| Stock descended from Currach Fleet stock, carried as frozen embryos and raised after landfall | `planets/tir-na-nog.md`, the Boirinn section and *Fields and Table* |
| Earth grasses sown over native ground; native life never replaced; Earth's animals pass it by | *Fields and Table*; the ruling of 2 November 2026 |
| Horses as often as flock animals; sure-footed, worked loose along the treeline | `planets/tir-na-nog.md` |
| The holdings are cooperative, and what that covers is not set out | **Chosen**. The planet page says *cooperative* and no page says more |
| A holding comes down in one family, with its grazing rights | **Chosen** (generalised). Órla's page: *"land that has answered to the same family for six generations"*, *"grazing rights"* |
| The record calls a family a clan | Sorcha Shepherd's page (*"clan life in the Boirinn Uplands"*). **Chosen** wording |
| Land tenure customs trace to the founding cooperatives | `planets/tir-na-nog.md`, *Settlement Character* |
| The Union Land Registry has measured the townlands since before the Union had a fleet | Sorcha Shepherd's page, first paragraph |
| The adjoining croft, the boundary dispute, four days a week at the registry | The same paragraph; S05E06C01 (*"a cousin's dispute over grazing rights"*) |
| What the registry's files hold is on her page and is not restated | **Chosen**. See *Kept clear of* |
| Not the world's most visited district | `planets/tir-na-nog.md` |
| A small turn of the mouth for anyone who comes up the hill with a form | S01E00C06, Shepherd's block. **Chosen** to give it as one daughter's account |
| Órla Shepherd, flockholder, sixth generation; her mother and her mother's mother | Her page |
| Each generation the record counts is a woman | S05E06C01 (*"six generations of women"*); Tissadelle's page. **Chosen** wording |
| *Shepherd* the working name, older than the enlistment by a couple of centuries | Tissadelle's page, *Home Ground* |
| Órla has never left Tír na nÓg | Her page |
| The road, the road gate with no lock, the post cart, the yard, the byre and loft, the house's north gable, scullery door and two small windows, the track, the home wall, the top wall, the dogs | S05E05C01, scenes 1 and 3. **Chosen** to say them in the Archive's voice |
| Worked by hand | Tissadelle's page, *Character Notes* |
| The count: the ewes through the gap, the hurdle, the back gate shut, in the yard before dusk, for longer than there is anyone to ask | S05E05C01, scene 1. **Chosen** to say it in the Archive's voice |
| Forty-three, counted twice; *a number you get once is only a number you got* | The same scene, quoted |
| The world keeps its technology out of sight; the two chapters show none at work | `planets/tir-na-nog.md`, *Settlement Character*. **Chosen**: the second half is an observation of S05E05C01 and S05E06C01 |
| A shallow fold behind the home pasture, pale-barked trees, the Hollow, worked around | S05E06C01; `planets/tir-na-nog.md`, *The Hollow* |
| The three wordings of the rule | The planet page; S05E06C01, the narration of Órla's block, quoted as what she holds; S05E05C01, scene 3, her two speeches to the sergeant. **Chosen** to set them side by side |
| *"It was the rule before the house had this roof."* | S05E05C01, quoted exactly |
| No reason given to Órla or her mother; *respect*; *a habit worth keeping regardless*; six generations never agreed why | S05E05C01; S05E06C01, Órla's block |
| Ordinary avoidances, many, most meaning nothing | `planets/tir-na-nog.md` |
| The sergeant a lowlander who asked for no reason; some field not ploughed, some stone not shifted | S05E05C01, scene 3 |
| Pale bark and the leaf lag; the two markers; the same pair at the Marsh Causeway; no magic; a Templatic-layer structure through ordinary trees | `planets/tir-na-nog.md`; S05E06C01, second and fourth `canon_facts` lines, with *Templatic* for their older word |
| In 2831 it had never been formally surveyed; no jurisdiction; nobody had invited them | The planet page and `dryadic-trees.md`. **Chosen** to date the sentence. See seam 8 |
| The data exchange, the leave, the two markers recognised from a bulletin, nothing filed, the reason offered as family | S05E06C01; Órla's page |
| *"It'll cost you the mystery..."* and *"Tell me walking..."* | S05E06C01, quoted exactly |
| Roots and layers on the way down; none of the sentences | S05E06C01, the end of Órla's block |
| Ten days later: the bulletin, the two Union land-survey entries, a coordinate string near the holding, the flag, fleet priority | S05E06C02; `dryadic-trees.md`. **Chosen** to say the place in the Archive's voice |
| A marker match is not, on its own, evidence of a connected cause | `dryadic-trees.md`, its own sentence |
| The Union's gate, the down craft, one liaison officer, where the Corps stops | S05E05C01, Galen's blocks; her page. **Chosen** to say the last in the Archive's voice |
| Invitation only, and only for its matter | S05E06C01, first `canon_facts` line |
| The council house down from the uplands; the holdings reached by a track; no distance | **Chosen** (joined). See seam 14 |
| The honour escort and its terms; a courtesy and no comment | S05E06C01, fifth `canon_facts` line; `celtic-union-of-planets.md` |
| The letter of three lines; *It is a courtesy and not a comment.* | S05E05C01, third `canon_facts` line and scene 1, quoted |
| Going home through that gate is rare | S05E05C01, Galen's block. **Chosen** to give it as her account |
| A detail of four with the colours under Sergeant Ní Dhuibhir; within sight at all hours | S05E05C01, first `canon_facts` line |
| She stood at the gate unopened, asked leave, and would have stood four on the road | S05E05C01, scene 1 |
| *"I would sooner not. It rains on the road."* and the two replies | The same scene, quoted exactly |
| The four day posts, twenty paces; two awake and two asleep in the byre loft | S05E05C01, scene 3; S05E06C01 (*"keeping its twenty paces"*) |
| The colours outside the home wall; *"They do not go over a house."* | S05E05C01, scene 3, quoted |
| The Union's flag flies with the honour escort and never over a world's own business | `celtic-union-of-planets.md`. **Chosen** to set it beside the colours |
| *"It's my hill,"* and the answer | S05E05C01, scene 3, quoted exactly |
| The back gate has the whole rear of the house; the night post at the north gable; the flat stone | S05E05C01, scene 3 and second `canon_facts` line |
| The ground note, and the captain's initial with no query | S05E05C01, scene 4, quoted exactly |
| Four in long coats, ceremonial rifles at rest, the farewells, back up the track | S05E06C01, Galen's block |

## Kept clear of

- **What becomes of Tissadelle Shepherd.** Nothing of Dock Seven, the loss, the notification that came up the hill, the Union's order on her standing, or anything after the early autumn of 2831.
- **The kept hill.** Seasons 6, 7 and 15 are set on a hill kept as the Boirinn Uplands inside an interior. Nothing of it is on the page, and no chapter of those seasons is cited or linked.
- **Details that come only from those seasons, left out for that reason:** the low wall Shepherd's great-grandmother built, and its third course that shifted a century before anyone reset it; first light on the hill, grey and then the gold of the Union's home star; three generations buried from the doorstep; the well; the clearing and its edge; the table, the kettle and the stores below the hill; the holding's oldest discipline as S07E01C02's `canon_facts` state it; the line that the holding's women knew a place that held something from a place that spoke; and the Union's public land register, which S06E02C01 and S07E01C03 cite for the land held under the name Shepherd for six generations.
- **Sorcha Shepherd's solving.** Her page is ungated, but nearly all of it follows the loss. The page takes only what stood before it: the adjoining croft, the boundary dispute and the registry. Left out: the registry's measurements that never converged, her rangefinder's two distances, her words for what the Hollow is, the file she closed in 2833, the Survey Corps team that walked the coordinate, and the strays moved back without comment. The page says that the registry's files are told on her page.
- **What the Hollow is.** The page says what the Tír na nÓg page and `dryadic-trees.md` already say, in their words, and no more. It gives no mechanism, no danger, and no account of what the rule protects against.
- **What Shepherd told her mother.** Marked on the page as not given.
- **Dryads.** `dryadic-trees.md` says that figures are reported at some groves. The page says nothing of whether any is reported here.
- **The comparison the planet page draws** between a folk practice and a survey doctrine. It is left on the planet page; the page here states no thesis.
- **Story-bible material that no page has published:** the field jackets and the crook (`civilian-dress.md`, *Proposed*); the Guard's cloth (`uniforms-and-insignia.md`, *Proposed*); the house as the image prompts describe it, and the drone in its gable (`images.md`); what kills a large animal on the hill (`ecology-design.md`, derived); the limestone pavement, which appears only in a portrait's `image_alt`.
- **The Irish in the chapters** (the sergeant's greeting, her rank for the Line Captain, Órla's name for the Corps). None is used in the Archive's narration. The only Irish on the page is the place name and the sergeant's surname, both published.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present, no poverty and no villain. Órla Shepherd is shown as a flockholder: the count, the walls, the rights, the refusal at the back gate. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery.

## Marked absent on the page

How many holdings the Uplands have, how much ground each holds, and the name of any family there but one. What the holdings share as cooperatives. Where the Shepherd holding lies, the name of its townland, and how far it is from the council house and the gate. Whether the conifers are native or planted. Whether the gorse is Earth's plant or a native one under a kept name. Whether the Shepherd holding runs horses. Who made the Hollow's rule, and when. Which of its three wordings is the oldest. What water the first line means. What else the district avoids, and whether any other avoidance is of the Hollow's kind.

Not stated and not marked: what the house is built of; who holds the other side of any other boundary; the sergeant's given name and her captain's name; what breed the flock is.

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first eighteen say something about the world, each derived from a chapter or a published page; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| A district | The Uplands are called a district, inside Tír na nÓg | The planet page's own word (*"not the world's most visited district"*) |
| The record stops at early autumn 2831 | The page follows the place no later | The tier decision, above |
| Never surveyed, dated | *In 2831 UCSD it had never been formally surveyed* | The two lore pages say it without a date. Dating it keeps the sentence true beside Sorcha Shepherd's page. See seam 8 |
| Three wordings | The rule's three forms set side by side, with *which is the oldest* marked absent | See seams 1 and 2 |
| Six generations of women | *Each generation the record counts is a woman* | From S05E06C01 and two character pages |
| Cooperative, undefined | *The record does not set out what the cooperation covers* | No page says what is shared |
| Holdings pass in families | Generalised from the Shepherd holding and the planet page's *same handful of families* | No second family is on record |
| *Clan* | Said to be the record's word where it follows one family closely | Sorcha Shepherd's page only |
| A boundary can stay in dispute for years | Generalised from one dispute | Her page calls it *the ordinary weather of clan life* |
| The registry | Its measuring of the townlands said in the Archive's voice, with a pointer to her page | Her page's first paragraph only |
| The parts of the holding | The gate, yard, byre, house, track and walls, in the Archive's voice | From Órla's block as the sergeant walked it. The page names the parts in the chapter's own nouns and draws no plan |
| The count | Said as the holding's standing custom | From Órla's block |
| Out of sight | The world's design register, and that the two chapters show no technology at work | The first half is the planet page's. The second is an observation, and it is set beside *worked by hand*. See seam 17 |
| The smell of the hill | Given as *one account* | Shepherd's block |
| The turn of the mouth | Given as one daughter's account | Shepherd's block, S01E00C06 |
| Near the holding | The flagged coordinate is *close to the Shepherd holding*, and names no holding or family | Shepherd's block, S05E06C02 |
| The gate | *The gate is where the Corps stops*, and that a Ranger going home through it is rare | Galen's blocks. The second is given as her account |
| The way up | The council house is down from the uplands and the holdings are reached by a track, with no distance | Joined from five sentences. See seam 14 |
| Title | *Boirinn Uplands*, without the article | As *Marsh Causeway* and *Threshold Station*. The chapters' `location:` lines and `dryadic-trees.md` use the same two words |
| Category and place fields | *Locations*; `galaxy: "Milky Way"`, `system: "Mannán System"`, `within: "Tír na nÓg"` | As the planet page. `within` puts it inside the world on the Atlas |
| `locationType` | *District* | A new value |
| `era` | *historical* | A world humans settled takes its settlement (`known-in-story.md`), and the holding is six generations old |
| `known` and `known_note` | *learned*; well known on Tír na nÓg and little visited, with the Hollow and its rule held by the one family | From the planet page and the chapters. The note is under 240 characters |
| `revealed_by` | `s05e05c01` | The first chapter set there, and the first whose body says *Boirinn Uplands*. S01E00C06 says *the Boirinn holdings* once. `revelation-ledger.js --check` raised no warning |
| `description` | What the place is, with no event | It shows under S05E05C01 in *From the Archive* |
| `plain` | The district, the grazing, the holding, the Hollow and its rule, the survey, the absences | It names Órla and Tissadelle Shepherd and no event after 2831 |
| Tags | `boirinn-uplands`, `boirinn`, `tir-na-nog`, `celtic-union`, `flock-holdings`, `grazing`, `highland-guard`, `dryadic-trees`, `locations` | No thread tag |
| Tense | The place in the present; the events of 2831 in the past | |
| The order of the page | The place, the ground, grazing, the holding, the Hollow, the gate and the Guard, what is not held | |
| *Templatic* | In the Archive's own voice; the older word nowhere on the page | The name rule of 24 December 2026. No quotation on the page contains the older word |
| *Holding* | The chapters' word. *Croft* is used once, of Sorcha Shepherd's, as her page has it | See seam 5 |
| No *shuttle* | *The Union's gate* and *down craft* | The ruling of 10 October 2026. See seam 15 |
| One link added | On the Tír na nÓg page, the word *Boirinn* in the first sentence of its Boirinn section now links here | No word of that page is changed |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |
| No image | None, and no prompt | See *Owed* |

## Figures, for Opus to check

No figure is new and none is computed.

1. **2831 UCSD**, early autumn: the `timestamp:` lines of S05E05C01, S05E06C01 and S05E06C02. **Ten days** later for the bulletin: S05E06C02's `timestamp:`.
2. **Sixth generation**; **six generations**: Órla's page, S05E06C01. **A couple of centuries**: Tissadelle's page.
3. **Forty-three** ewes, counted twice: S05E05C01, scene 1.
4. **Three** wordings of the rule, and **three** lines in Órla's: counted on the page from the three sources named.
5. **Four** of the Guard; **four** day posts; **twenty paces**; **two** awake and **two** asleep; **four days** of leave: S05E05C01, S05E06C01.
6. **Three lines** in the letter: S05E05C01, third `canon_facts` line.
7. **Four days a week**; **the better part of a decade**: Sorcha Shepherd's page.
8. **Two** older Union land-survey entries: S05E06C02, first `canon_facts` line; `dryadic-trees.md`.
9. **2723** for the Charter: S05E06C01, first `canon_facts` line.
10. `era: historical` rests on settlement, with no year computed. The pages read give no landfall year for Tír na nÓg.
11. **Quotations checked by script, character for character, against the source files in the worktree:** fourteen spans, all found.

## Seams found and not mended

1. **The rule's wording.** The planet page has *"stock are not grazed in it and children are not sent after strays there"*. S05E06C01 has *"Leave the water clear. Don't cut the pale wood. Don't linger past dusk."* S05E05C01 has *"Nobody stands at the back gate after dusk. Nor in the fold. Nor on this side of the pasture, once the count is in"* and *"you're in your own yard by dusk"*. Órla's page has *"clear water, uncut pale wood, no lingering past dusk"*. The page gives three and prefers none.
2. **Around, or in by day.** The planet page has the family work *"around rather than through"* the Hollow. S05E06C01 has *"You don't go in past dusk"* and *"Don't linger"*, which both allow going in by day, and a rule about its water and its wood.
3. **How old the rule is.** *"Longer than anyone living can source"* (the planet page); six generations (the chapters); *"older than the charter Tissadelle served under, older than the Union itself"* (Órla's block, S05E06C01); *"the rule before the house had this roof"* (S05E05C01). The pages read give no landfall year and no charter year for the Union, so the third could not be checked against the first two. The page quotes only the last, as hers.
4. **Generations and centuries.** Órla is the sixth generation (her page), with *"five generations of women before her"* (Tissadelle's page), and the name is *"older than her enlistment by a couple of centuries"* (the same page). Sorcha Shepherd's page has *"a surname six generations old"*. `uniforms-and-insignia.md` has the holding *"five generations back"*. Six generations and a couple of centuries agree only loosely.
5. **Croft, holding, flock-holding.** The Season 5 chapters and the planet page say *holding* and *flock-holding*. Órla's and Sorcha Shepherd's pages say *croft*, and so does S06E00C03. Órla's page uses both.
6. **Cooperative, family, clan.** The planet page has *"cooperative flock-holdings ... worked by the same handful of families"*. Órla's page has land that *"has answered to the same family"* and her own *"grazing rights"*. Sorcha Shepherd's page has *clan* and a boundary between two households. What is held in common is nowhere said.
7. **Outside the survey record.** `dryadic-trees.md` lists the two older Union land-survey entries, and then gives the Boirinn hollow as an instance that *"sits outside the survey record entirely"*, as if it were a further one. S05E06C02 makes one of those two entries a coordinate *"close enough to the Shepherd holding that 'close enough' was doing no real work as a hedge"*. The two pages mean the Rangers' own survey; the entry is the Union's.
8. **Never surveyed.** The planet page and `dryadic-trees.md` say in the present tense that the hollow *"has never been formally surveyed"* and that no invitation has been issued. Sorcha Shepherd's page has a Survey Corps team that later walked the Boirinn coordinate. The new page dates its own sentence to 2831 and leaves the other two pages as they are.
9. **The leaf lag.** S05E06C01 has *"a half-beat behind the wind"*; the caption under its clip has *"a third of a second"*; the planet page has *"a fraction of a second"*; `dryadic-trees.md` gives 0.1 to 0.4 seconds and puts the hollow *"inside the marker range"*. `open-questions.md` already notes the clip's figure. The page says *a fraction of a second*.
10. **Lowland flowers on the hill.** S05E06C01 has the uplands smell of *"the pale lowland flowers gone to seed"*. The planet page puts those flowers in the lowlands and wetlands.
11. **Whose plants.** The colonists kept old common names for native plants (the planet page), so *gorse* in S05E06C01 may be either Earth's or a native plant. The planet page's prose has *"Conifer stands"* among native trees, and the `image_alt` of its picture has a *"conifer plantation"*. The page marks both absent.
12. **What the stock eats.** `ecology-design.md` still derives that Earth's animals *"eat native producers"* on native ground. The ruling of 2 November 2026 and the planet page have them on Earth grasses, taking no interest in native life. The note is stale; the page follows the ruling.
13. **The house in pictures.** Órla's portrait has *"a low, rounded house with a turf roof"* in its `image_alt`. The picture of S05E05C01 has *"the pale stone gable of a dark-roofed house"*, and the pictures of the S05E06 episode page and S06E01C01 have a low longhouse of pale grey fieldstone under a seamless dark roof, which is the house he chose on 17 November 2026 (`images.md`). No chapter's prose gives the house a material. The page gives it none.
14. **Where things stand.** The detail goes *"down to the council house"*, watched from the gate office window (S05E05C01). The Guard brings Shepherd *"down from the uplands"* to the gate and starts *"back up the track"* (S05E06C01). Órla comes *"down from the uplands to the council house"* (her page). The sergeant goes *"down the road toward the townland"*, and her captain sits *"at a desk in the lowlands"*. No plan follows, and the page draws none.
15. **Shuttle.** The `location:` lines, Galen's page and S05E06C01 have a *shuttle gate*, an *aetoshuttle* and *"stepped off the shuttle"*. S05E05C01, written after the ruling of 10 October 2026, has *"the down craft"*. Published chapters stand as written. The page says *the Union's gate* and *down craft*.
16. **The old name of the layer.** The `canon_facts` of S05E06C01 and S05E06C02, and Órla's block, have the layer's older name. The pages have *Templatic*.
17. **Worked by hand.** Tissadelle's page has the holding *"worked by hand"*. The planet page has small repair robots at their upkeep out of sight on this world, and the image prompts put a drone in the house's gable. The page sets the first two side by side and decides nothing.
18. **Forty years.** Órla's page and S06E00C03 have *"forty local years"*; S05E05C01 has *"for forty years"*. No page gives the length of Tír na nÓg's year.
19. **Never written down.** S07E01C03 has the three lines *"never written down anywhere this station can reach"*, and S07E05C01 has a family that kept them *"without writing them down"*. S05E05C01, drafted later, has the Guard's ground note record the holder's rule for the back fold and the back gate, and a copy go to the Ranger liaison for the Corps' file. The note holds the fold and the hours and none of the three lines, so the two can both stand. The new page touches neither statement.

## Owed

- **An image.** The page carries none. Under the rule that every page carries an image it is pending, and it is Opus's. Three filed pictures of the Uplands already stand on the planet page (`lore/boirinn-uplands-mist.jpg`, `-waterfall.jpg`, `-horses.jpg`) and one could be borrowed. `images.md` also names a frame of his, a ridge over walled fields and a wood, that *"stays a candidate for a Boirinn page"*. No prompt is written here. Seam 13 bears on any picture that shows the house.
- **`dryadic-trees.md`.** Its link with the text *Boirinn Uplands* still goes to the planet page. Not edited: the brief allowed one added link and no other change to a published page.
- **The planet page's *See also*** does not list the new page. Not edited, for the same reason.
- **Unlinked mentions** on the pages of Órla, Tissadelle and Sorcha Shepherd and Sorcha Nic Dhiarmada. None is edited.
- **The chapters' `related:` lists** do not name the new page, since no chapter is edited. *From the Archive* will show it under S05E05C01 through `revealed_by`; *In the chapters* on the page will show the four chapters it cites.
- **`ecology-design.md`**, the Tír na nÓg section: the derivation in seam 12 wants bringing into line with the ruling of 2 November 2026. A story-bible fix, and not made here.
- **Opus's check** of the figures above and of the choices that say something about the world.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/boirinn-uplands.md` (new).
- `src/lore/planets/tir-na-nog.md`: in the first sentence of *The Boirinn Uplands*, the word *Boirinn* is now a link to the new page. An extension: nothing that stood is altered, and the page is not locked.
- `story-bible/intake-2026-12-27-boirinn-uplands.md` (this note).
- `changelog.d/2026-12-27-boirinn-uplands.md`.
