# Intake, 31 December 2026: Halvard Osei, a character page

No question is put to him here, so `open-questions.md` gains no entry. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new character page, `src/characters/halvard-osei.md`, for the Detective Senior Sergeant of Eden's Detective Bureau. Seven chapters have him in them (S02E01C02, S02E05C01, S02E06C01, S02E09C01, S02E12C01, S04E03C01, S04E07C02), one Codex log quotes a line as written in his hand, and until now he had a roster line on Rasa Oyelaran's page and no page of his own (`intake-2026-12-30-eden-detective-bureau.md`, *Owed*). The page gathers what the record says of him and adds no fact: no people, family, origin, age or looks, no motive, no case and no event. No chapter is told from his side, so the page is short and most of it says whose account each line is. No chapter, Codex entry or `canon_facts` line is edited, no image is made and no image prompt is written. Two pages gain one link each, on words already there. Drafted by Fable (Fable 5.2), at the brief of the coordinating session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His words

**origin: his.** 15 December 2026, verbatim, as `intake-2026-12-15-new-material.md` records it:

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction and not a ruling on the page below. He has not seen the page. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters, a published roster and a filed log, it moves nothing, it closes no shadow and gives no remedy, and a reader of Seasons 2 and 4 would know every line.

The brief's limits, kept: published pages and chapters are fixed; nothing on the page says or implies that he, or the bureau, knows what the chapters keep from the Superintendent about the cat and the rabbit; no spoiler his chapters withhold; no birth year, family, origin or appearance beyond what is published; no generic honorific; only the pronoun the record gives; no invented event, motive or case; the *sergeant at the desk* of S02E10C01 is not claimed as him; no picture generated.

## Confirmed before drafting

- **No page for him on `origin/main`** at `a542109b`. `src/characters/` held no `halvard-osei.md`, and no page carried the id.
- **No ruling that he should have none, and none about him at all.** Every line of `story-bible/` that names him or his rank was read: `intake-2026-12-20-the-years-line.md` (one line, on whose hand the cat's line is in) and `intake-2026-12-30-eden-detective-bureau.md` (seven lines, among them seam 10 and the note that no page for him exists). `open-questions.md` and `images.md` do not name him.
- **Kwame Reyes-Osei is another person**, a drafting officer of 2704 UCSD, and nothing joins the two names.
- `lib/locked-pages.json` is empty, so neither page that gains a link is locked.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` skill, and the `style-critic` skill and `prose-style.md` in their governing sections; S02E01C02, S02E05C01, S02E06C01, S02E09C01, S02E10C01, S02E12C01, S04E03C01 and S04E07C02, prose and front matter; the pages of Rasa Oyelaran, Priya Nakamura, Marisol Achebe, Wendell Albercombe, Bubochka, Knopka and Zhulik; `src/lore/eden-detective-bureau.md` and `src/lore/eden-bureau-uniform.md`; `src/codex/the-years-line.md`; `intake-2026-12-30-eden-detective-bureau.md` and `intake-2026-12-20-the-years-line.md`; `src/characters/cors-delveyne.md` and `intake-2026-12-27-cors-delveyne.md` (the shape of this note).

By passage, found by a search of every `.md` file under `src/` and `story-bible/` for *Osei*, *Senior Sergeant* and *sergeant*: Lev Saunders's page; Anselm Duarte's page and S04E03C02 (the sergeant there is Halcyon's bureau's); the Compact page, *Eden's Two Chains*; Agent Barsik's page; the character schema in `lib/content-schema.js`, `lib/character-image.js` and `src/_includes/character.njk`; `lib/editions.js` for the children's-tier tag. Every other *sergeant* the search found belongs to the Kingdom of the Five Islands, the Highland Guard or a Garda college, and none is on Eden.

Searched and found empty: a people, a family, an origin or a birth year for him; any description of him in prose beyond the roster's two words; a year in which he came to the bureau or took the rank; a line of his speech other than four words to a cat; a paper of his other than the line the log quotes; any statement of who hires or posts the bureau's detectives; any statement that he wears the uniform; any statement that he has been told what the cat and the rabbit are.

## What is quoted

Every italic run on the page is the record's own text. A script checked all fourteen as exact runs of the file named here, with typographic and straight quotation marks treated alike and the first letter's case allowed to differ.

| Source | Quoted on the page |
|---|---|
| `src/characters/rasa-oyelaran.md`, *The Bureau* | *a middle-aged, unflappable officer*; *He has never once needed to raise his voice at any of them, which he attributes to hiring well rather than to any particular gift for command.*; *middle-aged*; *reports up to Oyelaran in turn* |
| S02E05C01, Achebe's first block | *suitable for development*; *boring* |
| S02E06C01, Oyelaran's first block (the monitoring officer's list) | *found in his own boot* |
| S02E06C01, Bubochka's block (his speech) | *"Barsik. Put that down,"* |
| S02E09C01, Albercombe's first block | *The Senior Sergeant had assumed the Inspector was reorganising* |
| S02E10C01, Lev's block | *the sergeant at the desk* (the chapter's sentence opens with a capital) |
| S02E12C01, Nakamura's first block | *a man passing along something that had been passed to him*; *Senior Sergeant Osei* |
| S02E12C01, Bubochka's last block | *walked past and did not look twice* |
| `src/codex/the-years-line.md`, section 2 | *Station cat. Kept the cabinet warm all year. Was not the one who took the stamp.*; *Senior Sergeant Osei* |

## What each statement on the page rests on

In page order. *Record* means the source states it. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| He is the Detective Senior Sergeant of Eden's bureau; his given name | Rasa Oyelaran's page, *The Bureau*; Nakamura's and Achebe's pages |
| Four ranks; his is the second, above Detective and below Detective Inspector; its mark is two strokes | `eden-bureau-uniform.md`, *Who Has to Wear It* and *The Marks* |
| He supervises the three junior detectives and reports up to the Superintendent in turn; the two quoted sentences; the three names; all newly posted as of 2826 UCSD | Rasa Oyelaran's page, *The Bureau* |
| The record never writes from inside his head; seven chapters, late autumn 2826 to autumn 2828; every one told by somebody else; six give his rank and no name | Counted from the seven chapters' `povs:` lists and prose. **Chosen** (the framing paragraph) |
| Four words said aloud, to a cat; one written line that a log gives as his | S02E06C01; `the-years-line.md`. Counted |
| A referral reaches a junior detective down through him | `eden-detective-bureau.md`, *How a Matter Comes In*, where it is itself listed as chosen. **Chosen** (repeated here) |
| Spring 2827: the dry-stores discrepancy, Deck 7 galley, to Achebe, her first case of her own; the annotation; what she took it to mean; the annotation's author not said | S02E05C01, `description` and Achebe's first block |
| Early winter 2827: the lighting variance two days in the queue before he found it | S02E12C01, Barsik's first block |
| He handed it to Nakamura standing and she read it standing; the first referral with her name on it; the face she saw; who passed it to him not said | S02E12C01, Nakamura's first block. **Chosen** (the block's narration given as how she saw it) |
| His desk is on the bureau floor and the walkway passes it | S02E06C01, Bubochka's block: the cat *"came along the walkway"* and *"went past the Senior Sergeant's desk"*. **Chosen** (derived) |
| The post tray is on the desk | S04E07C02, Barsik's first block |
| Late autumn 2826: a mug on the desk, the courtesy rabbit in it for a week | S02E01C02, Barsik's block: *"a mug on the Senior Sergeant's desk, which was her exercise for the week"* |
| Autumn 2828: she was in the post tray; the envelope under Halcyon's seal, by the front desk, into the tray, half across her | S04E07C02, Barsik's first block |
| Neither chapter gives a word from him about it | S02E01C02 and S04E07C02, read through |
| Late spring 2827: fourteen objects in three weeks; a stylus from his desk; the monitoring officer's list | S02E06C01, Oyelaran's first block |
| Late winter 2828: the lens grinder on Deck 4, the contract matter, said to the Senior Sergeant and to the lift, down to the dock ring | S04E03C01, Albercombe's block |
| Autumn 2828: the envelope opened, a form for Eden's stores; told the Senior Sergeant and then the lift | S04E07C02, Barsik's and Albercombe's blocks |
| Neither chapter gives a reply | S04E03C01 and S04E07C02, read through |
| Three weeks; the whole floor took a second cat for the station cat; one cat on the books | S02E06C01, second `canon_facts` line; Barsik's first block |
| The record shows him make the mistake once, at his desk; the cat, the stylus, what he said, the slate; the cat did not put it down | S02E06C01, Bubochka's block |
| Barsik is the station cat, black, on the Superintendent's desk at the time; the second cat was Zhulik | S02E06C01, Bubochka's block and scene 3 |
| Late summer 2827: the unit, the thirteenth requirement, the shelf emptied night after night; the Inspector's question; the floor did not know; the junior detectives; what he had assumed | S02E09C01, scene 1 and Albercombe's first block; first `canon_facts` line |
| He went past the courtesy rabbit twice: the evidence tray, the two junior detectives and the monitoring officer; the afternoon, the lit and busy floor | S02E06C01, Bubochka's block; S02E12C01, Bubochka's last block |
| The log: a field log lodged with the Survey Archive; the habit nobody ordered; the last return of the year; one plain line about each animal's year in the notes field | `the-years-line.md`, section 1 and the Verification Desk annotation |
| Deep winter 2827; the cat's line as written by Senior Sergeant Osei, pencil and then ink | `the-years-line.md`, heading and section 2 |
| The stamp was the Inspector's, and the second cat had taken it that spring | S02E06C01, scene 3. **Chosen** (the Archive joins the log's line to the chapter) |
| Not initialled; the rabbit's line in a different hand that the log does not name; the Superintendent read both and signed them | `the-years-line.md`, section 3 |
| The return is the welfare office's paper and is not held; quoted on the log's reading alone | `the-years-line.md`, the Verification Desk annotation |
| The log is its authors' own paper; nothing says he knows it was kept | The log's own heading (*"Not submitted to Eden's compliance framework"*). The second half is an absence, searched |
| The one chapter that names him gives *Senior Sergeant Osei*, and so does the log | S02E12C01; `the-years-line.md` |
| Everything under *What the Record Does Not Hold* | The searches above. The uniform sentence rests on `eden-bureau-uniform.md`: *"The obligation is on the lower ranks, and it thins going up"*, *"Where the obligation stops exactly is not fixed in the record"* |
| Late summer 2827: the boy, the sergeant at the desk, what he was told; no name and no desk given | S02E10C01, Lev's first block. See seam 1 |
| The bureau's books; the record holds more on the two animals' own pages; nothing says he has been told | `eden-detective-bureau.md`, *On the Books*; the Compact page, *Eden's Two Chains*. The last sentence is an absence, searched |

## Kept clear of

- **What the cat and the rabbit are.** The page gives them as the bureau's books do, the station cat and the courtesy rabbit, and uses the name *Barsik* where he says it himself. The agency, its doctrine, the badge, the trainee, the exercises and the logs are not in the page's prose. The mug and the post tray are given as where a rabbit sat, and not as exercises. The log is named by its title and called *its authors' own paper*. The borrowed picture does name the agency and its two authors, which is the one place the page shows them (see *Chosen*, 8).
- **Who put the bag on the Inspector's blotter**, who carried the calendar to row C, and who led a boy to his cat. None is on the page. The floor did not know the first, and the page stops where the floor does.
- **The rest of the log.** Barsik's remarks on the line (that its first sentence is inaccurate, that he cannot correct it, what the line is worth to the agency) and the rabbit's own line stay in the log.
- **His reasons.** The page gives him none. *Unflappable* and the attribution to hiring well are the roster's words, quoted. Nakamura's reading of his face is given as hers.
- **The sergeant at the desk.** Marked as unidentified, and not claimed.
- **The Superintendent's unfiled suspicions**, her private list of the three junior detectives, and Jeeves.
- **What the chapters leave open.** What is in the envelope beyond *a form for Eden's stores*; the fifth stamp; Muffin; the heat at the galley wall; whether the Survey Corps' four pages came back.
- **2837.** S02E13C01 says nothing of the bureau's roster, and the page stops in 2828.
- **The peaceable present, the shut mysteries and the rest of the *Never without Dermot* list.** Nothing on the page touches any of them. It has no tier gate and moves none.
- No generic honorific; no real person, work or ideology; no Union Irish, since Eden is a Compact habitat.

## Marked absent on the page

Whose annotation *suitable for development* was. Who passed the lighting variance to him. Any word from him about a rabbit on his desk, or in reply to the Inspector. His people, his family, where he is from. His age beyond *middle-aged*. Any description of him. When he came to the bureau and when he took the rank. Who hires the bureau's detectives, and his part in it. Whether he reports to the Superintendent directly or through the Inspector. Whether he wears the bureau's jacket. Whether the sergeant at the desk in S02E10C01 was he. Whether he has been told anything about the cat and the rabbit, or knows that the log was kept.

Not stated and not marked: whose mug stood on his desk; whose boot his stylus was found in beyond *his own*, and whether he was wearing it; who laid the envelope across the rabbit; who named the station cat; whether he was in the room when it answered *the cat*; who holds his desk after the autumn of 2828; what he is like off the floor.

## Chosen, not ruled

Each is **origin: extension**, of the direction of 15 December 2026 and the rule of 31 October 2026. None says anything new about the world. All are his to amend.

| | Choice | What was chosen | Note |
|---|---|---|---|
| 1 | Tier and edition tags | General, with no gate. Tags `eden`, `detective`, `orbital-habitats-compact` and `undercover-pets.com`, with `senior-sergeant` for the rank | Those of Nakamura's and Achebe's pages, less `human` (choice 2). Oyelaran's page carries `detective-superintendent` and Albercombe's `inspector` in the same place. The `undercover-pets.com` tag carries the page on the children's edition, as it carries the other four officers. No `orbital-five-o` tag, as on Oyelaran's page, which has a Season 4 viewpoint and no such tag. The page links no glossary entry, so the children's glossary rule asks nothing of it |
| 2 | Species | No `species` field and no `human` tag; the page says the record does not name his people | The roster gives no species. Nakamura's block has *"the face of a man"*, which is not a statement of his people (the Cors Delveyne page, choice 4, is the precedent). He holds no `povs:` label. **The other course** is `species: Human` and the `human` tag, as on every other officer of the bureau. It is a two-line change, and the sentence under *What the Record Does Not Hold* would lose three words |
| 3 | Pronoun | *he* | S02E06C01 (*"He looked up"*, *"his own boot"*), S02E12C01, the roster and the log |
| 4 | `status` | *Active* | He is on the roster in 2826 UCSD, the year the statuses are keyed to, and on the floor in the autumn of 2828 |
| 5 | Title, `role`, alias | *Detective Senior Sergeant Halvard Osei*; *Detective Senior Sergeant, Eden Space Habitat detective bureau*; alias *Senior Sergeant Osei* | The roster's full form, as on Albercombe's page; the `role` worded as Nakamura's and Achebe's; the alias is the one form a chapter and the log use |
| 6 | No `plain:` or `plain_children:` line | None | As on Nakamura's, Achebe's, Knopka's and Zhulik's pages. Oyelaran's and Albercombe's have both. See *Owed* |
| 7 | No `known_codex` | None | The field lists what a character is aware of in-universe. Nothing says he knows the log exists |
| 8 | The picture | `codex/the-years-line.jpg` is borrowed, with that card's own alt text and a caption saying what it is | The cover of the log that quotes the one line given as his, as the Cors Delveyne page borrows the cover of the report that carries his first response. It has nobody in it. **It names the agency and its two authors**, on the page of a man the record never shows told of either; the caption says it is the Archive's cover for a log, and the page says the log is its authors' own. **The other courses:** `lore/eden-space-habitat.jpg`, the habitat's emblem card, which says nothing of him and nothing he does not know; or no picture until a portrait is made. Not taken: `lore/eden-bureau-uniform.jpg` (a young man in the bureau's jacket, who would be read as him), `chapters/s04e07c02.jpg` (a middle-aged man at a counter, who is the Inspector by the chapter and by `images.md`) and `chapters/s02e12c01.jpg` (the rabbit carrying the calendar, which that chapter keeps from the bureau) |
| 9 | Sections | *Down Through the Senior Sergeant*, *The Desk*, *On the Floor*, *The Year's Line*, *What the Record Does Not Hold* | The first heading is Achebe's phrase in S02E05C01. No *Character Notes* section: the record gives none to gather |
| 10 | The framing paragraph | *The record never writes from inside his head. … four words that he said aloud, which were said to a cat, and one written line that a log gives as his.* | It describes the page and may be cut without loss of a fact. Its first sentence is the Cors Delveyne page's |
| 11 | The practice restated | *A referral reaches a junior detective down through him.* | The bureau page's sentence, chosen there from the same two instances. S02E10C01 sends a junior detective out with no route named (seam 9) |
| 12 | *As she saw it* | The narration of Nakamura's block is given as how she saw his face | The block is hers. The other course is to quote the sentence with no attribution |
| 13 | *the walkway passes it* | His desk is placed by the walkway | Derived from one sentence of S02E06C01. Bubochka also reasons that the things went missing *"from the desks nearest the walkway"*, and a stylus went from his |
| 14 | *the mistake* | Taking the second cat for the station cat is called a mistake, and the page says the record shows him make it once | The chapter's own *"It was not Barsik."* The whole floor made it for three weeks by the `canon_facts` |
| 15 | The stamp glossed | *The stamp was the Inspector's, and the second cat had taken it that spring.* | Joins the log's line to S02E06C01, as `intake-2026-12-20-the-years-line.md` does. It may be cut |
| 16 | The log's standing | Everything from the log is given as the log's: *the log gives*, *the log says*, *quoted on the log's reading alone* | A Codex entry is valid for its authors and binds no canon, and the Verification Desk annotation says the return is not held |
| 17 | The sergeant at the desk | Mentioned once, under *What the Record Does Not Hold*, as unidentified | **The other course** is to leave S02E10C01 off the page altogether. The boy is named, since the chapter and his own page name him |
| 18 | The uniform and the hiring | Two absences are raised that no chapter raises: whether he wears the jacket, and who hires | Each comes from a published sentence (the uniform page's thinning obligation; the roster's *hiring well*). Either may be cut if the question is better left unraised |
| 19 | The closing line | *Nothing in the record says that he has been told any of it.* | A marked limit, placed last. The bureau page closes its own section on the same point for the Superintendent |
| 20 | The two links | On Rasa Oyelaran's page, his name in the roster line; on the bureau's page, *the Senior Sergeant* at its first mention, in *Two Doors* | Links only. No word on either page is changed |

## Figures, for Opus to check

Copied, each from the place named:

1. **Dates.** Late autumn 2826: S02E01C02. Spring 2827: S02E05C01. Late spring 2827: S02E06C01. Late summer 2827: S02E09C01 and S02E10C01. Early winter 2827: S02E12C01. Deep winter 2827: the log's heading. Late winter 2828: S04E03C01. Autumn 2828: S04E07C02. Each is the chapter's `timestamp:`.
2. **Four** ranks, his the **second**; **two** strokes: `eden-bureau-uniform.md`.
3. **Three** junior detectives; **2826 UCSD**: the roster.
4. **Two days** in the queue: S02E12C01. **A week** in the mug: S02E01C02 (*"for the week"*).
5. **Fourteen** objects in **three weeks**; **three weeks** for the floor's mistake; **two** of the junior detectives: S02E06C01.
6. **Deck 7** (the galley): S02E05C01. **Deck 4** (the lens grinder): S04E03C01.
7. **The thirteenth** requirement: S02E09C01.

Counted here, to be redone:

8. **Seven chapters**: the seven named at the top. A search of `src/seasons/` for *Senior Sergeant* and *Osei* finds these and no other.
9. **Six give his rank and no name**: all but S02E12C01.
10. **Four words** said aloud: *Barsik* / *Put* / *that* / *down*.
11. **Two sentences** on the roster: one ending *in turn*, one ending *command*.
12. **Twice** for a referral (S02E05C01, S02E12C01); **two chapters** with the rabbit on his desk (S02E01C02, S04E07C02); the Inspector telling him something **twice** (S04E03C01, S04E07C02); going past the rabbit **twice** (S02E06C01, S02E12C01).
13. **Three more things** the log says: not initialled; a different hand; read and signed.
14. **Fourteen** italic runs on the page, all found in their sources.

## Seams found and not mended

1. **The sergeant at the desk** (carried from `intake-2026-12-30-eden-detective-bureau.md`, seam 10). In S02E10C01 Lev is told where the rabbit is by *"The sergeant at the desk"*, who says it *"the way grown-ups say things they think are jokes"*. Lev's page has *"The sergeant said"*. The roster has one sergeant. No chapter says the sergeant was Osei, or whether the desk was the front desk or his own. The page marks it and claims nothing. If he is ever ruled to be the same man, this page, Lev's and the bureau page's *Who keeps the front desk* each want a line.
2. **Found in the queue, and passed to him.** S02E12C01 has the referral *"in the queue two days before the Senior Sergeant found it"* (Barsik) and has him hand it on *"with the face of a man passing along something that had been passed to him"* (Nakamura). S02E02C01 has *"the compliance queue that empties onto Detective Inspector Albercombe's desk"*, and S02E05C01 sets Achebe's referral, which came down through him, beside *"anything that has ever fallen off the bottom of that queue"*. Whether he reads the queue himself or is handed what the Inspector's desk lets go is not said. Both may hold. The page gives the two sentences and says the chapter does not say who passed it to him.
3. **Whose annotation.** *Suitable for development* came *"down through the Senior Sergeant with the annotation"*. Neither the chapter, Achebe's page nor the bureau page says who wrote it. The page marks it.
4. **Nobody looked at the shelf, and he had assumed.** In S02E09C01 Bubochka has *"Nobody on the floor looked at the shelf"* for twelve nights, and Albercombe has *"The Senior Sergeant had assumed the Inspector was reorganising"*, which reads as his having seen the shelf change. A glance and a look may be different things, or the assumption may be his answer on being asked. The page quotes the sentence and gives no twelve nights.
5. **In turn.** The roster has Albercombe report *"to Oyelaran directly"*, the junior detectives report *"through the Senior Sergeant rather than to Oyelaran directly"*, and Osei report *"up to Oyelaran in turn"*. Whether *in turn* is direct or through the Inspector is not said. In the chapters the Inspector tells him things and asks the floor things, and no chapter shows him report to anyone. Marked on the page.
6. **Hiring well.** The roster has a Senior Sergeant attribute his quiet to hiring. The same roster has the three junior detectives *"newly posted"*. No page says who hires or posts a detective on Eden, or that a Senior Sergeant has a part in it. Marked on the page.
7. **The boot.** The stylus from his desk was *"found in his own boot"*. In the same chapter a door toward the transfer berths is *"propped open with a boot"*, and the boot is mentioned three times. No chapter says whose boot that is. The page joins nothing.
8. **The mug.** A mug is on his desk in S02E01C02. Bubochka's page has *"a supply mug"*, her portrait has a mug in the filing room, and the log's line for the rabbit has *"Sat in a mug most of the year"*. Whose mug it is, and whether these are one mug, is not said. The page says a mug stood on the desk.
9. **Not every matter comes down through him.** The bureau page says a referral reaches a junior detective down through the Senior Sergeant, from two instances. In S02E10C01 the Inspector's office says the bureau *"might like to send somebody"*, and Achebe goes *"because she was junior and because she was already standing up"*, with no route named. The page repeats the bureau page's sentence and shows the two instances.
10. **The line in his hand is a Codex statement.** `the-years-line.md` is valid for its authors, and its annotation says the return is not held. No chapter shows him write anything. The page gives the line as the log's reading throughout. A chapter that showed the return would settle it either way.
11. **Barsik reads the line as fond, and the page does not.** The log calls it *"a fond line"* and corrects its first sentence. Both are its author's view. The page quotes the line and adds no reading of it.
12. **The uniform.** The uniform page puts the obligation on *"the lower ranks"*, says *"A detective working a deck wears the jacket"* and *"A superintendent is not required to"*, and does not fix where it stops. A Senior Sergeant falls between. No chapter or picture dresses him. Marked on the page.
13. **The picture of S04E07C02** shows *"a middle-aged man in a soft dark jacket"* at a counter. By `images.md` and the chapter he is the Inspector. The roster's one word for Osei's age is the same word, so a reader could take the frame for him. It is not borrowed.
14. **His given name.** *Halvard* is on the roster and on two detectives' pages, and in no chapter. Pren Halvard of Threshold Station carries it as a surname. Nothing joins them, and the page says only where the name stands.

## Wanted links, none made

- `src/characters/priya-nakamura.md` and `src/characters/marisol-achebe.md`: *Detective Senior Sergeant Halvard Osei* in each opening paragraph.
- `src/characters/knopka.md`, `zhulik.md` and `bubochka.md`: *the Senior Sergeant*, where each first has it.
- `src/lore/eden-bureau-uniform.md`: **Detective Senior Sergeant** in the ladder, which could link the page or stay general.
- `src/lore/eden-detective-bureau.md`: its *See also* line, which would be a change of wording and so was left.
- `src/codex/the-years-line.md`: its *See also* line. The body is its authors' text and takes no link.
- `src/characters/lev.md`: *The sergeant*. **Not wanted** unless seam 1 is ruled.
- Chapter prose is not linked by name.

## What is owed

- **The figures above (Opus).**
- **A portrait (Opus).** None was made and no prompt was written, since image prompts are Opus's. A portrait would decide his people, face, build and dress, and the dress turns on seam 12. What the record gives a prompt writer: a man; *middle-aged*; *unflappable*; a desk on the bureau floor with the walkway beside it, a slate, the post tray and, in 2826, a mug; boots. It gives no face. `images.md` holds the bureau's look as guessed.
- **The canon check** of a Fable draft: every fact, link and qualification against the sources named above.
- **A Benevolent Critic read.** None was run here. The style scan was (`style-scan.py` against the character pages: no machine shape flagged; *does not* at 1.7 times the baseline, which is the marked absences).
- **Choice 2**, the species, which Opus may settle by precedent, and **choice 8**, the picture, if the habitat's card is preferred.
- **The children's edition.** The page is carried there with no `plain_children:` line, as Nakamura's and Achebe's are. A line would be Opus's to write.
- **The wanted links**, where Opus judges them worth a mechanical change.
- **Seam 1**, which is his: whether the sergeant at the desk is the Senior Sergeant.
- `lib/season-backs/s02.md` and `s04.md` are not touched. The rule for them binds new chapters, and he holds no viewpoint.
- `scripts/ruling-check.py` was run on this intake.

## Where it lands

- `src/characters/halvard-osei.md`, new.
- `src/characters/rasa-oyelaran.md` and `src/lore/eden-detective-bureau.md`: one link each, on words already there.
- `changelog.d/2026-12-31-halvard-osei.md`.
