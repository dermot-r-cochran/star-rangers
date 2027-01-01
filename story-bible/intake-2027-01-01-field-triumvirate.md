# Intake, 1 January 2027: the Field Triumvirate, a lore page

Nothing here waits on him, so `open-questions.md` gains no entry. Two choices he may want to make are set out near the end, each with a recommendation that stands meanwhile. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and the pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/field-triumvirate.md`, titled *The Field Triumvirate*: the three senior officers the charter lets convene in the field when a decision cannot wait, and the one convening the record follows, Line Captain Shepherd's off Dock Seven at 0410 in the mid-autumn of 2831 UCSD. Until now the body had one section of `src/lore/star-rangers-command-hierarchy.md`, which gives the clause. No page gathered how a convening is held, what its log carries, or who read the log afterwards.

**It designs nothing.** It names neither of the other two officers, gives neither a word, and adds no event, date, figure, custom or mechanism. It does not say whether the decision at Dock Seven was right. Where it says in the Archive's voice something a chapter gives in one character's block, or makes one general sentence over several instances, the statement is listed below as chosen. No chapter, Codex entry, `canon_facts` line, lore page or engine file is edited, and no link is added to any published page. It borrows one filed picture, looked at before it was chosen, with new alt text. No image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from the coordinating session. The figures and the quotations are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a fill choice under that direction, made by the session that briefed the draft. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds what the record already tells.

## Confirmed before drafting

- **There is enough for a page.** The brief asked for this check first. The page on rank gives the clause in full: the three conditions, the two compositions, the floor at Field Officer, what the body can never authorise, and one sentence naming the Dock Seven convening as the standing example of the named composition. Beyond that the record holds the conduct of that convening and the afterlife of its log. S05E06C03 has the open channel before it, the three members, each condition as it was spoken and what each rested on, the statement on the log of what the decision was not meant to save, the carrying, and the dissent entry. S06E00C01 quotes the dissent entry and the line's notice, and says where the log stops. Five readings of the log are on the record (Wender's, Kane's, counsel's, the Survey Archive's filing, and the inquiry's closing report), with a sixth account in the Codex. None of that is gathered on any lore page.
- **No page for it on `origin/main`** at `3aaecaa7`. No file under `src/` carries the title, and `field-triumvirate` was a tag on the page on rank only.
- **No ruling forbids a page.** `open-questions.md` and `rulings-history.md` were searched for *Triumvirate*. Neither holds a ruling on the Field Triumvirate. What was found elsewhere is listed in the next section.
- `lib/locked-pages.json` is empty. No published page is edited in any case.

## The rulings the page was written to

- **The clause has two compositions in strict order of preference** (settled 29 July 2026; `changelog/1.10-1.19.md`). The page gives both in one paragraph and links the page on rank for the rest.
- **The Archive's narration says *Archwarden* in every period; a document of before 2833 keeps its own style** (`intake-2026-09-29.md`). The page says *Archwarden* and says that the log carries the older style. It quotes no line of the log that names the rank.
- **Wender's time is by her own station's clock** (`intake-2026-10-10.md`, third item, as the chapter now stands). The page gives the time with its clock.
- **The tapers are a boundary phenomenon, not fauna** (10 December 2026; `CLAUDE.md`, *The Unfounded are re-derived*). The page says so in the chapter's terms. See seam 13.
- **The record ranks no character, and no generic prefix.** Officers are given by rank and name.
- **A Codex author's statement is that author's.** The one sentence from Wender's funeral address is given as hers.
- **Left unstated since 2 November 2026** (`intake-2026-11-02.md`): whether a made mind holding Chief's rank may be counted among the three most senior officers available. The page does not raise it.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` skill; `src/lore/prime-ganglion.md` and `intake-2027-01-01-prime-ganglion.md` (the form of this page and this note); S05E06C03, prose and `canon_facts`; the section *The Field Triumvirate* of the page on rank, with *The Ladder*, *Who a Ranger Answers To* and *What the Triumvirate Is Not*; `src/codex/wender-funeral-address.md`; `changelog.d/README.md`.

By passage, found by search for *Triumvirate*, *0410*, *convened*, *the clause* and *dissent*: S01E00C06, S06E00C01, S06E02C01, S06E03C01, S06E07C01, S07E01C03, S07E02C01 and S07E05C01, with the `canon_facts` of each and the scene round each passage; S00E03C01 for the charter's jurisdiction limits; `src/lore/sufficient-cause.md`, `dock-seven.md`, `the-oversight-council.md`, `rank-insignia-and-uniform.md` and `star-rangers-safety-corps.md`; the pages of Tissadelle Shepherd, Karla Wender, Galen Kane and Rutger Voss; `src/codex/shepherd-among-the-comparanda.md`; `src/timeline/2831-dock-seven-last-stand.md`; `lib/season-backs/s05.md` and `s06.md`; `src/journal/a-name-you-have-to-argue-with.md`; in the story bible, `intake-2026-09-29.md`, `intake-2026-10-10.md`, `intake-2026-11-02.md`, `cascade-structure-and-limits.md` at its two mentions, and `intake-2026-12-27-sufficient-cause.md`.

The picture `lore/star-rangers-command-hierarchy.jpg` was looked at.

**The tier of each source.** Seasons 1, 5, 6 and 7 belong to the `tissadelle-arc` thread (`lib/storyline-threads.js`), which names no `tier`. None of the nine chapters holds a `tier=` block (searched). The funeral address carries no overlay tag. Nothing is drawn from a page tagged for the church-space overlay.

**What a reader of Season 5 may be told.** The page's `revealed_by` is S05E06C03, so its `description` shows under that chapter in *From the Archive*. The `description` and the `plain:` line say that there is such a body, that the record follows one convening, that the conditions were spoken one at a time, and that nobody dissented. All of that is in the chapter itself. They add that the log was read afterwards, and name no reader and no outcome. The body is open, as every Archive page is.

Searched and found empty: a name for the *Sufficient Cause*'s Archwarden or for Dock Seven's Starwarden; any word spoken by either in the convening; the wording of what was put to the three; any rule for how a Field Triumvirate carries; any other convening, by place or year; a Safety Corps review or a report to the Council of High Captains on the Dock Seven convening; the year the clause was written.

## What each statement on the page rests on

In page order. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| Three officers may decide in the field what would otherwise wait | The page on rank, *The Field Triumvirate*, first paragraph |
| *most of what it holds is a log* | **Chosen** (the wording). Seven of the nine chapters read name the log. The other two name only the Triumvirate at the head of the ladder |
| The three conditions | The page on rank, quoted exactly |
| The named three, and the fallback with its floor | The page on rank, paraphrased |
| Where the safeguards lie; *in the open* | The page on rank, two spans quoted exactly |
| Shepherd's convening, aboard the *Sufficient Cause* off Dock Seven | S05E06C03, scene 2 |
| An aperture held open for four months past its transit; a licensed concern working there | S05E06C03, scenes 1 and 2 |
| The open channel: asked to close it, not able, not permitted or not able, would have to come back | S05E06C03, scene 2, paraphrased from the dialogue |
| Convened at 0410, by the clause and in the open | S05E06C03, quoted exactly |
| The three members; the relay, the boundary desk listening, the log running | S05E06C03, quoted exactly |
| The named composition reached in full | The page on rank, quoted exactly. See seam 1 |
| The log carries the older style | The page on rank, *On the clause's wording* |
| Each condition and what it rested on; the third said slowly | S05E06C03, five spans quoted exactly |
| Not the tapers, said on the log in as many words | S05E06C03, quoted exactly |
| The tapers: glowing knots, a boundary phenomenon, not alive | S05E06C03, sixth `canon_facts` line |
| The Combine was rendering them | **Chosen** (the wording). S05E06C03: *a rendering permit*, *what they rendered*, *stopped rendering* |
| What she was acting on | S05E06C03, quoted exactly |
| Carried; the dissent logged because there was none | S05E06C03, quoted exactly |
| The dissent entry, quoted once, with a time against it | S06E00C01, Kane's block, quoted exactly |
| The reader's remark on a log with no dissent | S06E00C01, two spans quoted exactly |
| What carried is shown by what she did next | **Chosen** (the reading). S05E06C03: *Then she took the* Sufficient Cause *in to close the aperture* |
| The notice's seven words | S06E00C01, quoted exactly. Counted |
| The log stops where the Triumvirate carried; what is not in it | S06E00C01, quoted exactly; the three things named are the chapter's and the notice's |
| The notice does not say what order she stayed under | S06E00C01, Kane's block |
| *built to be read by people who were not there* | **Chosen** (one general sentence, from *a record built to be second-guessed*) |
| Five readings, and a sixth account in the Codex | **Chosen** (the count) |
| Wender: whose command Shepherd was under | S06E07C01, third `canon_facts` line |
| Wender: 0447 by her own station's clock; read twice; the two readings; *Countermand nothing* | S05E06C03, Wender's block, four spans quoted exactly |
| Kane: the third day, the open request, two days, from the dissent entry, forwards | S06E00C01, fourth `canon_facts` line and his block |
| Kane: three conditions; two officers; no boundary certificate; complete; a clause for going in | S06E00C01, four spans quoted exactly |
| Counsel: the submission, thirty-one citations, the second claim, what it disputed | S06E02C01, its first two `canon_facts` lines, Wender's block and Rook-7's block |
| The Survey Archive: filed adjacent, no note, the ground | S06E02C01, fourth `canon_facts` line, quoted exactly |
| Counsel in the summer of 2832 turned the page | S07E05C01, quoted exactly |
| The inquiry: closed sixty-three days after; its finding; sixty leaves; thirty-eight citations | S06E07C01, first two `canon_facts` lines, Wender's block and Sen's block |
| The address's one sentence | `wender-funeral-address.md`, quoted exactly, given as hers |
| Four accounts describe the log in nearly the same words | **Chosen** (the general sentence), over the four spans quoted above |
| Whose each reading is; the Archive enters no view on what the three decided | **Chosen** |
| The clause's reporting and review; none shown for Dock Seven | The page on rank, *What it is not*; the search |
| Convenings before 2833; no other followed or named; no fallback convening | The page on rank, quoted exactly |

## Kept clear of

- **Whether the decision was right.** Wender's block has *"Everything Shepherd had done was right"*, and her address has the later order as correct. Neither is on the page. What the page takes from her block is the High Captain's check that the clause was satisfied, and the two words she keyed. The inquiry's finding is given as the inquiry's, and Kane's as Kane's.
- **The order by which she stayed.** It was not the Field Triumvirate's, and the page says only that the log stops before it and that the notice does not say what order she stayed under. S06E03C01 is not cited: it is set inside the interior.
- **What answered the intrusion, and what Tobble did.** Nothing of either is on the page. Tobble's block counts the Triumvirate log among the ship's records, and that is left on the ship's page, where it already is.
- **The survey flag and the coordinate.** Counsel's first claim, the flag's four lines and the land register stay on their own pages. The page gives the second claim only, since it was laid on the convening.
- **The other two officers.** No name, no pronoun, no word. A Journal entry says *he* of the officer who went out on the last shuttle. No chapter does, and the page does not.
- **The Cascade.** `cascade-structure-and-limits.md` draws a parallel between the Field Triumvirate and the Cascade's own shape. It is story bible only and is not on the page.
- **The charter day.** S00E03C01 is not cited. See seam 7.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery.

## Marked absent on the page

The names of the Archwarden and of Dock Seven's Starwarden, and anything either of them said. The words in which the question was put to the three, and the words of what carried. How a Field Triumvirate carries. Who may convene one. The text of the log beyond the lines quoted. The time against the dissent entry, and how long the convening took. What the boundary desk said or entered. Where the log was kept while it ran. The report to the Council of High Captains and the Safety Corps' review, for Dock Seven. What a High Captain may countermand once a Field Triumvirate has carried. Any other convening, and any convening in the fallback composition. When the clause was written, and by whom.

Not stated and not marked: whether the survey flag is part of the log (seam 5); which sense *log open* has (seam 4); whether a made mind may sit (the ruling list above).

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first ten say something about the world, each in the Archive's voice from the record's own words; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| The opening | *The record holds one such decision closely, and most of what it holds is a log.* | A dry opening, as the Archive's pages have. It is the search's result |
| What carried | *What carried, the chapter shows by what she did next.* | No source gives the motion's words. The notice has *Aperture closed* two sentences on |
| The tapers and the Combine | *the Combine was rendering them* | One clause, so that the sentence about the tapers can be followed. The market and the stabiliser are left on the Combine's page |
| The log's purpose | *built to be read by people who were not there* | From *a record built to be second-guessed* |
| The count of readings | Five, and a sixth account in the Codex | Lindahl read the notice, not the log, and is not counted. Rook-7's count of citations is given under counsel. Sen's withdrawn comparison is not counted |
| Wender's *it* | *It reached Karla Wender … at 0447* | The chapter has *"Wender got it at 0447"*, and then *"She read the Triumvirate log twice"*. The page keeps the chapter's *it* |
| Wender's second reading | *as an officer who had taught the doctrine the log was written in* | Her verdict is left off. See *Kept clear of* |
| The same words | *Wender, Kane, the inquiry and the address describe the log in nearly the same words* | One general sentence over four quoted spans. Counsel and the desk are not claimed for it |
| Whose each reading is | *Each reading is its reader's.* | So that the inquiry's finding and Kane's judgement are not taken for the Archive's |
| No view | *enters no view of its own on what the three decided* | The brief's limit, said once on the page |
| Narration from viewpoint blocks | Shepherd's block (the convening), Wender's (her readings), Kane's (the log from its end), Sen's and Rook-7's (the counts) | Each is given as the chapter's or as that reader's, never as the Archive's own finding |
| A page of its own | The Field Triumvirate apart from the page on rank | That page gives the clause. This one gives a convening |
| Title and file name | *The Field Triumvirate*; `field-triumvirate.md` | The section heading on the page on rank |
| Category | *Institutions* | As the page on rank |
| `known`, `known_note` | `specialist`, with a note that the log is on the open record | As the page on rank. S06E02C01 has *the Corps' own open record* |
| `era` | `historical` | The page on rank says that the charter recognises the body, and the charter is of 2723 UCSD. The other course was to leave the field off, since no source dates the clause (seam 7) |
| `revealed_by` | `s05e06c03` | The first chapter in story order whose prose names a Field Triumvirate. S01E00C06 names only the Triumvirate at the head of the ladder. No `revised_by`: the page is new |
| `description` and `plain` | The body, one convening, the conditions one at a time, the dissent entry, later readers unnamed | They show under S05E06C03 |
| Tags | `field-triumvirate`, `triumvirate`, `star-rangers`, `command-hierarchy`, `chain-of-command`, `tissadelle-arc`, `tissadelle`, `dock-seven`, `threshold-station`, `last-stand`, `line-captain`, `institutions` | From the page on rank and the ship's page. Not `young-star-rangers`, which the page on rank carries: every chapter this page draws on is the Tissadelle arc's |
| The picture | `lore/star-rangers-command-hierarchy.jpg`, the card of the page on rank, with new alt text | The alt says whose card it is, what it shows and reads, and that it is no picture of a Field Triumvirate. See choice 2 below |
| Headings | *The Clause*, *Convened*, *One at a Time*, *Not the Tapers*, *Carried*, *Read Afterwards*, *What the Record Does Not Hold* | Two are the chapter's own words |
| Order of the readers | By the date each first read | The Survey Archive's two dates are kept together |
| No links added | No published page gains a link to this one | The brief's limit. See *Owed* |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |

## Figures and quotations, for Opus to check

No figure is new and no span is computed. Each is copied or counted.

1. **0410**: S05E06C03 and the notice in S06E00C01. **0447 by her own station's clock**, **eleven hours**: S05E06C03, Wender's block.
2. **Mid-autumn of 2831 UCSD**: the `timestamp:` line of S05E06C03. **Late autumn of 2831, sixty-three days after**: S06E07C01. **Summer of 2832**: S07E05C01. **Mid-autumn of 2832**: the funeral address.
3. **Four months**, **nine hundred people**: S05E06C03. **Forty-one minutes**, **eleven people**: S05E06C03 and the notice. **Twenty kilometres**: S06E02C01.
4. **The third day**, **two days**: S06E00C01. The fifth day is not on the page.
5. **Thirty-one** citations in the submission: S06E02C01, Rook-7's block. **Thirty-eight** in the closing report, **sixty leaves**: S06E07C01. The two counts are of two documents.
6. **Seven words**: *Field Triumvirate convened 0410, carried, log open.* **Three words**: *It was complete.* **Her first two words**: *Countermand nothing.*
7. **Five readings and a sixth account**: Wender, Kane, counsel, the Survey Archive, the inquiry; the address.
8. **2833**: the restyling, on the page on rank.
9. **Quotations checked by script, character for character, against their files.** Thirty-nine spans: five from the page on rank; sixteen from S05E06C03, in Shepherd's block and Wender's; ten from S06E00C01; four from S06E02C01; two from S06E07C01; one from S07E05C01; one from the funeral address. All thirty-nine were found verbatim, and the script found no quoted span on the page that was not on its list. Each was then checked by eye against the source named beside it on the page.

## Seams found and not mended

None is indexed in `open-questions.md`, since none is a genuine dilemma. The first is the one most worth his eye, and the thirteenth is worth Opus's.

1. **The nearest vessel was her own.** The clause asks for the Archwarden of the nearest vessel. The page on rank says the named composition is *"independent by construction"*, and gives as its reason that *"A Line Captain, another vessel's Archwarden, and a Starwarden joining by relay are three different commands, and no one of them owes their posting to the others."* The same page gives Dock Seven as the named composition reached in full: *"a Line Captain, her vessel's second, and a station Starwarden joining by relay"*. At Dock Seven, then, two of the three were a captain and the second of her own hull, which is one officer short of what that page calls the fallback's weakness. Counsel's second claim stands close to this and does not make the point. The inquiry found the body convened by the clause. The new page says *her own ship's second* and quotes the page on rank's own sentence. It does not use the word *independent*. Nothing was edited. See choice 1 below.
2. **Who convenes.** The clause, as the page on rank gives it, says who sits. It does not say who convenes. The chapter has the ranking Line Captain convene, the log has *"Entered by the convening officer"*, and counsel has *"on her own motion"*. Marked absent.
3. **How it carries.** *"The Triumvirate carried"*, and the notice has *carried*. No source says whether two of three carry, or what a dissent that is made does to the action. Marked absent.
4. ***Log open.*** Three senses are on the record: the log running while the three decided (*"the log running"*; Kane's *"it wanted the log run in the open while they decided"*); a log that can be sent for by open request (Kane's request; *"the Corps' own open record"*); and a log not yet closed, as the station registry holds Rook-7's Dock Seven log open. The notice's *log open* could be any of the three. The page quotes the notice and does not choose.
5. **Whether the survey flag is in the log.** S07E05C01 has *"The survey flag was in the log. All four lines of it were there in the Line Captain's hand"*. S06E02C01 has the submission filed *"adjacent to the Triumvirate log — the whole log, the fourth line of the flag included"*, but its `canon_facts` list the log, the flag and the land register as three records, and Rook-7 counts citations of the log and of the flag apart. The page leaves the flag off.
6. **The conditions, as written and as spoken.** The page on rank has *"diplomatic and procedural approaches"* and a *"threat to life"*. The chapter has *"procedural approaches tried and failed"*, and gives what she acted on as a held aperture off a station of nine hundred people, without the phrase. The inquiry found each condition standing on its own. The page quotes both as they stand.
7. **When the clause was written.** The page on rank says the charter recognises the body. S00E03C01 has the charter signed in 2723 UCSD without *in exceptional circumstances* in its jurisdiction limits, and with a mandate that is *"Humanitarian. Operational."* Kane's block has the clause *"set down beforehand, and not by her"*. The two do not contradict, since a Field Triumvirate confers no jurisdiction on a planet or in a habitat. But no source says whether the clause was in the charter as signed or came later. Marked absent. The page's `era` follows the page on rank.
8. **Reporting and review.** The clause has every action reported to the Council of High Captains and reviewed by the Safety Corps, with the Provost track where conduct is disputed. The chapters show the line's notice, a High Captain reading the log, and the Oversight Council's inquiry, which the clause does not name. They show no Safety Corps review of the convening. Marked absent.
9. **0410 and 0447.** Wender has it at 0447 *by her own station's clock*, eleven hours stale (ruled as a marked clock, `intake-2026-10-10.md`). The Farline Courier Guild's file, on the ship's page, has its couriers diverted at 0447, and those digits are on another clock. Nothing joins the two. The page gives Wender's time with its clock and leaves the Guild's off.
10. **Countermand.** Wender's two words imply that something could still have been countermanded eleven hours on. The page on rank says nothing of countermanding a Field Triumvirate. Marked absent.
11. **The log and the hull.** Tobble's block counts *"a Triumvirate log"* among the ship's records, and the hull was not recovered. The log is nonetheless on the open record. The relay to Dock Seven and the boundary desk listening make that unremarkable, but no source says where the log was kept. Marked absent.
12. **The interior's log.** S06E03C01 has the ship's log, as the interior keeps it, carry the Triumvirate and the three conditions. It is interior material and is not on the page.
13. ***The animals.*** Wender's funeral address has Shepherd state on the log *"that the thing she was acting to protect was not the animals, because they had no standing and she was not empowered to act for them"*. The chapter, as it has stood since the tapers were re-derived on 10 December 2026, has *"The tapers were not anyone. There was no one there to act for"*. The address is a Codex entry and the word is its author's. It may also be a word the sweep of 10 December did not reach. The page quotes another sentence of the address. Nothing was edited.
14. **The other pages.** The ship's page links *Field Triumvirate* to the section on the page on rank. Dock Seven's page, Shepherd's, Wender's, Kane's and the page on rank name the body or its log with no link to the new page. None was edited.

## The two critic passes

- **From the reader's seat** (a read by the drafter on the `benevolent-critic` skill's first-pass questions; the skill itself was not run, and the Opus review is the critic's). The page closes nothing the chapters leave open. It gives no verdict on the decision and says where each verdict on the record comes from. It does not reassure: its last section is what the record lacks, and that includes the review the clause itself requires. Debts: none new.
- **Line by line** (a read by the drafter against the `narrative-prose` skill; the `style-critic` scan was not run). No dash. One sentence was cut for being false as first written (*all of them describe the log in the same way*), and now names the four it is true of. One blockquote that stopped in mid-sentence was cut back to its whole sentence. The dates keep their years, since dates are absolute.

## Two choices he may want to make

Neither is a genuine dilemma, and nothing waits on them: each stands as recommended unless he says otherwise. Each opens with what he has already said.

1. **The nearest vessel (seam 1).** What he has said: the clause's two compositions were settled on 29 July 2026 (`changelog/1.10-1.19.md`), with the named composition called independent by construction and Dock Seven noted as its standing example. No words of his were found on the case where the nearest vessel is the convening officer's own. No reason beyond the entry is recorded.
   - (a) **Recommended** (`origin: recommendation`). Leave both pages as they are. The clause asks for the nearest vessel's Archwarden, her own was the nearest, and the inquiry found the body convened by the clause. The sentence on independence then describes the usual case and not every case, and the new page does not lean on it.
   - (b) Clarify the page on rank: that the nearest vessel may be the convening officer's own, and that independence is what the named composition usually has. That edits a published page, as a clarification, and is his to order.
   - (c) Leave the pages and let a chapter meet it, in an inspector's or counsel's mouth. That is new narrative, and would make the seam a matter the story has noticed.
2. **The picture.** What he has said: every page carries an image, borrowed where need be (15 November 2026, for readability and for visual readers); an institution takes an emblem card; image prompts are Opus's (29 November 2026).
   - (a) **Recommended** (`origin: recommendation`). Keep the card of the page on rank, borrowed. Its alt text says whose card it is.
   - (b) A card of the page's own, from `scripts/make-emblem-card.ps1`. Its epithet line would be authored.
   - (c) A diagram: three seats and three conditions, drawn from the clause. It would need care to show no more than the clause says.

## Owed

- **An Opus read** of the figures, the quotations and the canon check, and of seam 13.
- **A picture of its own, if he wants one** (choice 2). No picture is generated and no prompt is written here.
- **Links, if wanted** (seam 14). A mechanical edit to published pages, left for Opus.
- **The chapters' `related:` lists** do not name the page, since no chapter is edited. *From the Archive* will show it under S05E06C03 through `revealed_by`, and *In the chapters* will list the five chapters the page cites.
- **The rule of three.** This is one more lore page gathered in this shape, each with an intake of this form and a quotation check written afresh. The offer of a skill with its check as a script under `scripts/` is recorded as owed in `intake-2026-12-29-compact-administration.md`. Nothing was built here.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/field-triumvirate.md` (new).
- `story-bible/intake-2027-01-01-field-triumvirate.md` (this note).
- `changelog.d/2027-01-01-field-triumvirate.md`.
