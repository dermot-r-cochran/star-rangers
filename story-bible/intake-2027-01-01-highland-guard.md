# Intake, 1 January 2027: the Highland Guard, a lore page

Nothing here waits on him, so `open-questions.md` gains no entry. Two choices he may want to make are set out near the end, each with a recommendation that stands meanwhile. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and the pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/highland-guard.md`, titled *The Highland Guard*: the ceremonial body of the Celtic Union's military whose honour escort goes with a Star Ranger on personal leave. Until now the Guard had a clause on the Union's page and a section of the Boirinn Uplands page. The Union's page says what the Guard is. The Boirinn page tells the 2831 escort from the hill. No page gathered the Guard itself: the form of its order, its dress and colours, how the order is carried, how the escort is read, and its one appearance away from the hill.

**It designs nothing.** It gives the Guard no size, commander, quarters, founding date, Irish name, rank ladder or uniform colour. It names no new person and adds no event, date, figure, custom or mechanism. Where it says in the Archive's voice something a chapter gives in one character's block, or makes one general sentence over several instances, the statement is listed below as chosen. No chapter, Codex entry, `canon_facts` line, lore page or engine file is edited, and no link is added to any published page. It borrows one filed picture, looked at before it was chosen, with new alt text. No image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from the coordinating session. The figures and the quotations are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a fill choice under that direction, made by the session that briefed the draft. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what the record already tells.

## Confirmed before drafting

- **There is enough for a page.** The brief asked for this check first, against the two pages that already name the Guard. The Union's page gives the Guard's place (the ceremonial military's own body, set apart from the Garda an Uachtaráin), the protocol in one sentence, the flag, and one reading of the escort. The Boirinn Uplands page gives the 2831 detail on the holding: the four posts, the colours at the wall, the night post, the paragraph of the ground note, and the descent. Neither holds the following, all of it on the published record: the text of the order and that it is *the usual form*; that the Union copies order and ground note to the Ranger liaison, who may confirm the dates and amend nothing; the Guard's dress as the chapter gives it; what the fourth line of the order has turned into on other leaves, and what decides that; the sergeant at the gate office and her question; why she would not sit in the holder's kitchen; her answer about her captain; the farewell at the gate as three people read it; the desk's reading in Season 6; that the protocol applies on Drithane; and the Guard at the council house door.
- **No page for it on `origin/main`** at `a88a64ae`. No file under `src/` carries the title. `highland-guard` was a tag on the Boirinn page and on two chapters.
- **No ruling forbids a page.** `open-questions.md`, `rulings-history.md`, `uniforms-and-insignia.md` and `civilian-dress.md` were searched for *Highland Guard*. What they hold is listed in the next section.
- **The fourth chapter.** The brief named three chapters, which is what a search for *Highland Guard* finds. A search for *the Guard* finds a fourth: S06E00C03, *Effective on Departure*, published 8 December 2026 at his *"Yes, as recommended"* (`open-questions.md`, *The two unslotted scene drafts*). It has the Guard at the council house door, in its prose and in its first `canon_facts` line, and it carries the tag `highland-guard`. Tissadelle Shepherd's page repeats the line. The page draws on the chapter as published and on nothing else for that section.
- **No unpublished draft was used.** The brief set this limit. Every statement on the page rests on a published chapter or a published page, named in the table below. See seam 12.
- `lib/locked-pages.json` is empty. No published page is edited in any case.

## The rulings the page was written to

- **The Highland Guard is part of the ceremonial military** (**origin: his**, 10 September 2026, verbatim *"Highland Guard is part of the ceremonial military"*; `intake-2026-09-10.md`, twenty-fourth section). The Union's page carries it, and the new page follows that page's words.
- **Left unestablished on purpose, the same day:** whether the Guard is the whole of the ceremonial military or a body within it, and whether it is raised on one world or six (`open-questions.md`, the Uachtarán section). *Anything he has ruled unestablished* is on the never-without-Dermot list. The page marks both absent and settles neither.
- **The Garda an Uachtaráin is the one standing formation, and is not the Guard** (10 September 2026, eighteenth and twenty-second sections). The page says so in the Union page's terms.
- **The escort in Wyn's voice** (21 September 2026, his *"Approved"*; `intake-2026-09-21.md`): *glossed in Wyn's voice as the Union's own version of the family's rule and nothing further*. The page quotes Wyn's sentence as Wyn's and adds nothing to it.
- **The Guard's look.** The chapter gives *"the long coat and the plain cap with nothing lettered on either"*. The check, the knotwork clasp and the upland colours in `uniforms-and-insignia.md` are under *Proposed* and have not been accepted; `civilian-dress.md` says the same. The filed picture of the sergeant was remade on 22 December 2026, after his *"Sergeant and headstone still look dated, but Orla herself looks great"*, and filed at his *"File both"* (`images.md`, sections 142 and 143). That approves a picture. It is not a ruling on the Guard's colour. The page gives the chapter's clause and says that the chapters give no colour. See choice 1.
- **No branch of the Star Rangers is military; the militaries are the polities'** (10 September 2026). The page keeps the Guard the Union's.
- **The peaceable present, and no guns-and-spaceships.** The rifles are ceremonial and at rest, as every source has them, and the page says no more of them.
- **Union Irish is never the Archive's own narration** (`prose-style.md` §11; the `language-design` skill). The only Irish on the page is inside the quoted order, and in names the record already has: *Garda an Uachtaráin*, *Seanad*, *Uachtarán*, *Ní Dhuibhir*. No Irish name is coined for the Guard.
- **The record ranks no character, and no generic prefix.** The sergeant is given by rank and name.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` and `language-design` skills; `src/lore/field-triumvirate.md` and `intake-2027-01-01-field-triumvirate.md` (the form of this page and this note); S05E05C01, S05E06C01 and S06E00C03, prose and `canon_facts`; `src/lore/boirinn-uplands.md`; the *Structure*, flag and *Reconnection* sections of `src/lore/celtic-union-of-planets.md`; section 2 of `uniforms-and-insignia.md`; `changelog.d/README.md`.

By passage, found by search for *Highland Guard*, *the Guard*, *escort*, *guard detail*, *Ní Dhuibhir* and *ceremonial*: S06E02C01 (its `canon_facts` and Sen's block); the pages of Catherine Galen, Tissadelle Shepherd, Órla Shepherd and Wyn; `src/lore/planets/tir-na-nog.md` and `drithane.md`; `src/lore/the-ladder-in-other-tongues.md`; `src/lore/shore-leave-and-neutrality.md`; the Uachtarán entry of the canonical glossary; the index of S05E05; in the story bible, `intake-2026-09-10.md` (eleventh, eighteenth, twenty-second and twenty-fourth sections), `intake-2026-09-21.md`, `intake-2026-12-27-boirinn-uplands.md`, `civilian-dress.md`, `open-questions.md` and `rulings-history.md` at their lines on the Guard, and `images.md` at the three entries for `s05e05c01.jpg`.

The picture `chapters/s05e05c01.jpg` was looked at.

**The tier of each source.** Seasons 5 and 6 belong to the `tissadelle-arc` thread (`lib/storyline-threads.js`), which names no `tier`. None of the four chapters holds a `tier=` block (searched). Nothing is drawn from a page tagged for the church-space overlay.

**What a reader of Season 5 may be told.** The page's `revealed_by` is S05E05C01, so its `description` shows under that chapter in *From the Archive*. The `description` and the `plain:` line hold only what the two Season 5 chapters and the Union's page hold. Neither names the council house or Season 6. The body is open, as every Archive page is.

Searched and found empty: a size, a commander, quarters or a founding date for the Guard; an Irish name for it; a rank other than sergeant and captain; a given name for Ní Dhuibhir, or any name for her captain or the other three; a colour for the coat or the cap in any chapter or page; an escort shown on any world but Tír na nÓg; the text of the protocol.

## What each statement on the page rests on

In page order. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| A military that is mostly ceremony; the escort its most visible face | The Union's page, *Reconnection with the Solar System* |
| *It has seen one duty closely, and a door once* | **Chosen** (the wording). The search's result |
| Shepherd's four days at home, a detail of four | S05E05C01 and S05E06C01 |
| No Union-wide executive; law left to each world; the military sentence | The Union's page, *Structure*, one span quoted exactly |
| The ceremonial military's own body; apart from the Garda an Uachtaráin | The Union's page, one span quoted exactly |
| Whole or part, one world or six: not established | The search. Ruled unestablished, 10 September 2026 |
| The one member named is a lowlander; the order written at a desk in the lowlands | S05E05C01, Órla's blocks and Galen's |
| No jurisdiction on a planet; inside the errand and outside it after | The Union's page, *What that caution looks like in practice* |
| The rule, as a blockquote | S05E06C01, fifth `canon_facts` line, quoted exactly |
| *The protocol is the Union's, and not one world's* | **Chosen** (one general sentence), from *within Union territory* and the Drithane page |
| Applies on Drithane unchanged | `drithane.md`, quoted exactly |
| The liaison, the standing agreement, forty orders filed | S05E05C01, Galen's first block |
| The order, in full; *the usual form* | S05E05C01, quoted exactly |
| *It has five lines* | **Chosen** (the count). The chapter calls *Within sight at all hours* the fourth line and the sergeant's the last |
| The rank and corps in the Union's Irish, the Union's rendering | `the-ladder-in-other-tongues.md` |
| Written by the sergeant's captain | S05E05C01, the sergeant's own words in scene 3 |
| Copied to the liaison; nothing amended; the dates confirmed | S05E05C01, first `canon_facts` line and Galen's block |
| The ground note: written that night, open to anyone, initialled, three pages, no query | S05E05C01, scenes 3 and 4, two spans quoted exactly |
| The dress in one clause | S05E05C01, quoted exactly |
| Nothing the Union marks carries lettering | The Union's page, *The flag*, quoted exactly |
| Four long coats, seen from a window | S05E05C01, scene 4, quoted exactly |
| Ceremonial rifles, every mention at rest | S05E06C01; the Union's page; the Boirinn page |
| The colours; the flag's three occasions; its six stars | S05E05C01; the Union's page, *The flag* |
| Cased until the door; not over a house | S05E05C01, two spans quoted exactly |
| The fourth line, read twice; what it has become; what decides it | S05E05C01, Galen's first block, six spans quoted exactly |
| The sergeant at the gate office; one in ten; the three lines of dialogue | S05E05C01, quoted exactly |
| At the road gate; *It is your ground*; tea standing; the quarrel | S05E05C01, scenes 1 and 3, quoted exactly |
| The post moved; the note's sentence; the captain may send it back | S05E05C01, scenes 3 and 4, quoted exactly |
| *He did not send it back* | **Chosen** (the wording). The note came back initialled, with no query |
| Four posts set; the moving one at twenty paces; two awake by night | S05E05C01, scene 3; S05E06C01, Shepherd's block, quoted exactly |
| What the holder expected and what she met | S05E05C01, scene 3, two spans quoted exactly |
| The descent and the farewell | S05E06C01, Galen's block, two spans quoted exactly |
| Five readings | **Chosen** (the count and the gathering). Each reading is quoted from its own source |
| The desk's reading, late autumn of 2831 | S06E02C01, its `timestamp:` line and Sen's block, two spans quoted exactly |
| *Each reading is its reader's, and the Archive's is one of the five* | **Chosen** |
| The order read in the council house; before whom | S06E00C03, first `canon_facts` line, two spans quoted exactly |
| The chapter uses the short name | S06E00C03; S05E05C01 has *the Guard* throughout. See seam 6 |
| The Guard at the door, being correct | S06E00C03, Shepherd's block, quoted exactly |
| Her mother crossed the floor; nobody stopped her | S06E00C03, fourth `canon_facts` line |
| Visiting delegations under Union escort | `tir-na-nog.md`, *Role in the Union* |

## Kept clear of

- **A second telling of the visit.** The posts by name, the colours at the wall, the back gate, the north gable and the stone are on the Boirinn page. The new page gives the order's meeting with the house rule in three sentences and links that page.
- **The Hollow, and what is in the fold.** Not on the page. The note's own words are quoted: the reason was not given and not asked.
- **Why the order was read in the council house.** The page gives the order's three terms, as the chapter's record and Shepherd's page give them, and none of its reasons. It does not use the word *expelled*.
- **A verdict on the escort.** The page gathers five readings and chooses none. The Union page's reading is given as one of the five.
- **The Proposed look.** The check, the clasp, the upland colours and the old-pattern rifles of `uniforms-and-insignia.md` are not on the page.
- **The Gardaí of Tír na nÓg.** The canonical glossary names them. No lore page does, so the new page does not.
- **Any unpublished draft.** None was used.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery.

## Marked absent on the page

Whether the Guard is the whole of the ceremonial military or a body within it, and whether it is raised on one world or six. Its size, its ranks beyond sergeant and captain, who commands it, where it is quartered and when it was raised. Why it is called Highland. Any name for it in the Union's Irish. The words of the protocol. How a detail is chosen and who decides which sergeant an order names. Ní Dhuibhir's given name, her captain's name and the names of the other three. The colour and cloth of the coat, any mark of rank, and what the rifles are. What the Guard does besides the escort. Whether it stands at the Seanad's sittings or the Uachtarán's occasions. Whose escort visiting delegations have. An escort on any other Union world. What the other forty orders turned into. At the council house: in what capacity the Guard stood there, how many, and under what order.

Not stated and not marked: whether the colours came down to the gate at the end of the leave (seam 5); which charter specified the farewell (seam 1); whether the Guard at the council house door was one of the four who would file a report (seam 6).

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first seven say something about the world, each in the Archive's voice from the record's own words; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| The opening | *It has seen one duty closely, and a door once.* | A dry opening, as the Archive's pages have. It is the search's result |
| The protocol's reach | *The protocol is the Union's, and not one world's.* | From *within Union territory* in the canon fact, and the Drithane page's sentence |
| The count of lines | *It has five lines.* | The chapter numbers two of them, the fourth and the last. The order as quoted has five sentences |
| The captain's answer | *He did not send it back.* | The chapter has the note back with his initial and no query |
| The ground note as practice | *A second paper follows the first, and the Union copies it to the liaison in the same way.* | The canon fact has the Union copy *such an order, and the detail's ground note*. That the ground is walked first is told of 2831 only, and the page says so |
| The readings | Five, gathered under one heading, each named for its reader | The holder's *It's my hill* is given inside the sergeant's reading, since the reply is the sergeant's |
| Whose each reading is | *Each reading is its reader's, and the Archive's is one of the five.* | So that the Union page's sentence is not taken for a verdict |
| The council house | A short section of its own, from S06E00C03 as published | The brief named three chapters. See *Confirmed before drafting* and choice 2 |
| Narration from viewpoint blocks | Galen's (the order, the fourth line, the farewell), Órla's (the sergeant on the ground), Shepherd's (the coat at twenty paces, the farewell, the door), Wyn's sentence | Each is given as the chapter's or as that reader's |
| A page of its own | The Guard apart from the Union's page and the Boirinn page | Those give its place and one visit. This one gives the Guard |
| Title and file name | *The Highland Guard*; `highland-guard.md` | The name the chapters and the Union's page use |
| Category | *Institutions* | As the Field Triumvirate and the Prime Ganglion |
| `known`, `known_note` | `learned`, with a note that it is well known on the Union's worlds | The holder knows *the Guard's dress* at sight. No source says how widely the Guard is known, so the note is a choice |
| `era` | `recent` | As the Union's page: the Union entered the record within the last generation. No source dates the Guard itself |
| `revealed_by` | `s05e05c01` | The first chapter in story order whose prose names the Highland Guard. No `revised_by`: the page is new |
| `description` and `plain` | The Guard's place, the escort, the dress, one detail of four, what is not held | They show under S05E05C01, and hold nothing from Season 6 |
| Tags | `highland-guard`, `celtic-union`, `tir-na-nog`, `boirinn`, `tissadelle-arc`, `tissadelle`, `galen`, `orla`, `institutions` | From the chapters and the Boirinn page |
| The picture | `chapters/s05e05c01.jpg`, the picture of *Before She Is Met*, with new alt text | It is the one filed picture of anyone of the Guard. The alt says whose picture it is, what it shows, and that no picture of a detail is filed. See choice 1 |
| The coat's colour in the alt | *dark grey-green* | The alt describes the file as looked at. The chapter's own alt has *dark green*. The page's text gives no colour |
| Headings | *Where It Stands*, *The Escort*, *The Order*, *Coat, Cap and Colours*, *The Fourth Line*, *The Farewell*, *How It Is Read*, *At the Council House*, *What the Record Does Not Hold* | One is the chapter's own phrase |
| A speech cut to its last sentence | *"It makes the standing look like a quarrel."* | The sentence ends a longer speech in the chapter. The words are exact; the opening quotation mark is the page's |
| No links added | No published page gains a link to this one | The brief's limit. See *Owed* |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field, and no Irish name for the Guard is on record |

## Figures and quotations, for Opus to check

No figure is new and no span is computed. Each is copied or counted.

1. **Early autumn of 2831 UCSD**: the `timestamp:` lines of S05E05C01 and S05E06C01. **Late autumn of 2831**: S06E02C01. **Autumn of 2831**: S06E00C03.
2. **Four** of the Guard; **four** day posts; **twenty paces**; **two** awake by night; **four days** of leave: S05E05C01, S05E06C01.
3. **Forty** orders filed before this one: S05E05C01 has *"she had filed it forty times"* and then *"filed the order with the other forty"*.
4. **Five lines** in the order; **the fourth** and **the last**: counted, and S05E05C01.
5. **Three pages** of ground note: S05E05C01. **Three lines** in the letter: S05E05C01.
6. **Four words**: *It is your ground.* **One in ten**: S05E05C01.
7. **Six** stars, **six** charter worlds, **three** occasions for the flag: the Union's page.
8. **Five readings**: the sergeant's, the officer's, the liaison's, the Union page's, the desk's.
9. **Quotations checked by script, character for character, against their files.** Forty-five spans: twenty-eight from S05E05C01; seven from S05E06C01; two from S06E02C01; three from S06E00C03; four from the Union's page; one from the Drithane page. Forty-four were found verbatim. The forty-fifth is the cut speech listed above, whose words were then matched without the page's opening quotation mark. Each was also checked by eye against the source named beside it on the page.

## Seams found and not mended

None is indexed in `open-questions.md`, since none is a genuine dilemma. The first two are the ones most worth his eye.

1. **Protocol or charter.** The canon fact has *Union protocol* assign the escort, as *a courtesy owed the Union's own charter*. Galen's block has the farewells said *"the way the charter specified"*, and Shepherd's has them *"exactly what the charter required"*. The Union's page lists what the confederal charter covers, and says it covers *only* those three things: mutual defence, shared protocols, and the rotating council. An escort's farewell is not among them. The chapter does not say which charter it means. The page quotes both chapters as they stand, and the Boirinn page already has *as the charter specifies*.
2. **Five words.** Galen's block says of the ground note: *"The note did not know either, and said so in five words"*. The note's sentence is *Reason not given and not asked.*, which is six. The line is not on the new page. It is an arithmetic slip in a published chapter, or a count of some other five words, and is left for him or for Opus.
3. **Where she is met.** The order has the officer met *"at the council house door"*, after the errand. Galen's page has a Ranger arriving on leave pass out of Corps jurisdiction *"the moment Union escort takes over"*, which reads as the gate. The chapters have Galen see the officer through the gate to the council house in uniform, on the errand. The page follows the order.
4. **Reaches, or is returned to.** The canon fact has the escort last *until she reaches Ranger-cleared transit off-world*. The order has *until she is returned to Ranger-cleared transit*. The page quotes each in its place.
5. **The colours at the gate.** S05E05C01 has the detail go down with the colours cased. S05E06C01, written earlier, has four of them at the gate with ceremonial rifles at rest, and no colours named. S05E05C01 names no rifles. Neither contradicts the other. The page says that the escort carries both, as the Union's page and the order do, and does not say what was carried on which morning.
6. **The Guard at the council house.** S06E00C03 says *the Guard* and never *Highland Guard* in its prose or its `canon_facts`; its tag is `highland-guard`. Shepherd's block has *"four people who would file a report about this and one who would not"*. A clerk, two Union officers and the Guard make four only if the Guard at the door is counted as one. The chapter does not say how many stood there, or whether she was under escort that day. The page quotes the chapter and marks the rest absent.
7. **Highland, and a lowlander.** `uniforms-and-insignia.md` has the Guard as *a ceremonial escort of Tír na nÓg's uplands*. The sergeant is from the lowlands and her captain's desk is there. The 10 September intake already notes that the uplands are where the Guard was seen and not where it is bounded. The page says that the origin of the name is not on record.
8. **How many Rangers come through.** Galen had filed forty such orders, and a Ranger going home is rare, since the Union's people *"did not, on the whole, go into the Corps"*. The Union's page says that the Union supplies the Rangers' officers *"in greater number than any polity beyond the Concord"*. Both can stand if most escorted Rangers are not the Union's own. No source says so. The page gives the forty and leaves the rest.
9. **The story bible's note on the Guard is stale in four places.** `uniforms-and-insignia.md`, section 2, cites the chapter as `s05e02c01` (it is S05E06C01 since the renumbering), quotes *"no more warmth than the occasion strictly required"* where the chapter has *"the occasion required"*, gives the Shepherd holding *five generations* where the record has six, and has the escort run *from arrival* where the canon fact has *from the moment she is met*. Not edited here.
10. **The picture and the Proposed look.** The same note proposes heather, slate and peat, a muted check, and a worn-gold knotwork clasp. The first filed frame gave the coat peat-grey. The frame now filed gives it a plain pine green with a pale line at the hem, and its chapter's alt says *dark green*. The chapter gives no colour. See choice 1.
11. **The order does not name the Guard.** The order as quoted has *Honour escort of four* and a sergeant, and no name for the body she belongs to. The sergeant names it herself at the gate, in English. The page quotes the order and says nothing of this.
12. **A stale status line.** `scene-draft-expulsion-parting.md` opens by saying that it was placed as S06E00C03 and that the chapter is the text of record. Its next paragraph still says *draft, unpublished*. Nothing was taken from that file. The page's council house section rests on the published chapter and on Shepherd's page.
13. **Already listed elsewhere.** The Boirinn intake's seams 14 (where the council house, the gate and the townland stand) and 19 (a house rule *never written down*, and a ground note that writes part of it down for the Corps' file) bear on this page as well. Neither is restated on it.
14. **The other pages.** The Union's page, the Boirinn page, Galen's page, the Drithane page and the four chapters name the Guard or its escort with no link to the new page. None was edited.

## The two critic passes

- **From the reader's seat** (a read by the drafter on the `benevolent-critic` skill's first-pass questions; the skill itself was not run, and the Opus review is the critic's). The page closes nothing the chapters leave open. It does not say what the escort means, and it says whose each reading is. It does not reassure: the Guard is correct at a door and the page does not say what that was worth to anyone. Debts: none new.
- **Line by line** (a read by the drafter against the `narrative-prose` skill; the `style-critic` scan was not run). No dash of the page's own. One sentence was cut for being false as first written (that the chapter gives the Guard one sentence at the council house; it is named in two blocks). Three general statements about what a detail does were put back into the past tense of 2831, where only 2831 shows them. The dates keep their years, since dates are absolute.

## Two choices he may want to make

Neither is a genuine dilemma, and nothing waits on them: each stands as recommended unless he says otherwise. Each opens with what he has already said.

1. **The Guard's look (seam 10).** What he has said: on 22 December 2026, of the remade picture of the sergeant, *"Sergeant and headstone still look dated, but Orla herself looks great"*, then *"four or five rounds is allowed"*, then *"File both"* (`images.md`, section 143). No reason beyond the dated look is recorded. No words of his were found on the proposed check, clasp and colours of `uniforms-and-insignia.md`, which was put to him on the first frame (`images.md`, 24 November 2026); no answer was found.
   - (a) **Recommended** (`origin: recommendation`). Leave the look where the chapter leaves it: a long coat, a plain cap, nothing lettered. The filed picture stays a picture, and the proposal stays a proposal. The page changes nothing and needs nothing.
   - (b) Rule the filed picture's look to be the Guard's: plain dark green, one pale line at the hem, a close cap. The proposal would be retired, and the page could then give a colour.
   - (c) Rule the proposal in for full ceremony, at the gate and with the colours, and keep the plain coat for a sergeant walking ground. That would need his word on the check and the clasp against the 22 December *dated*, and a picture of the four.
2. **The council house section.** What he has said: on 8 December 2026, *"Yes, as recommended"*, placing *Effective on Departure* as S06E00C03 (`open-questions.md`, *The two unslotted scene drafts*). No reason beyond the recommendation is recorded. The brief for this page named three chapters and did not name that one.
   - (a) **Recommended** (`origin: recommendation`). Keep the section. The chapter is published, its record names the Guard, and a page on the Guard that left it out would say less than the record does.
   - (b) Cut the section and the two lines that lean on it (*a door once* in the opening; the last sentence of the council house absence). The page would then be the escort only, and Shepherd's page would remain the one Archive page that has the Guard at that door.
   - (c) Keep the section and add the link the other way, from S06E00C03's `related:` list. That edits a published chapter's front matter and is left for Opus.

## Owed

- **An Opus read** of the figures, the quotations and the canon check, and of seams 1 and 2.
- **A picture of its own, if he wants one** (choice 1). No picture is generated and no prompt is written here. A picture of the four at the gate would decide the look.
- **Links, if wanted** (seam 14). A mechanical edit to published pages, left for Opus.
- **The chapters' `related:` lists** do not name the page, since no chapter is edited. *From the Archive* will show it under S05E05C01 through `revealed_by`, and *In the chapters* will list the four chapters the page cites.
- **The rule of three.** This is one more lore page gathered in this shape, each with an intake of this form and a quotation check written afresh. The offer of a skill with its check as a script under `scripts/` is recorded as owed in `intake-2026-12-29-compact-administration.md`. Nothing was built here.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/highland-guard.md` (new).
- `story-bible/intake-2027-01-01-highland-guard.md` (this note).
- `changelog.d/2027-01-01-highland-guard.md`.
