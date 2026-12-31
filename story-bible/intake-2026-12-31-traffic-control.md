# Intake, 31 December 2026: Traffic Control at Threshold Station, a lore page

No question is put to him here, so `open-questions.md` gains no entry. Nobody was available to answer questions while this was made, so every choice was made and is marked. Everything Fable chose is listed under *Chosen, not ruled* and stands unless he says otherwise. Every seam found between the chapters and the pages is listed under *Seams found and not mended*. All of it is his to amend.

**What this is.** One new lore page, `src/lore/threshold-traffic-control.md`, titled *Traffic Control*: the part of Threshold Station that kept and dropped a lock margin in 2826 UCSD and shut the Dock Seven approach in 2831 UCSD, each on its own authority. Four chapters turn on it (S01E02C03, S01E04C01, S01E06C01, S06E06C01), a fifth carries its state forward (S07E07C02), one Codex filing reports its view, and until now it had no page: one word in a list on `threshold-station.md`, two sentences on `dock-seven.md`, and a line each on the pages of Cors Delveyne and Mera Soln.

**It designs nothing.** It invents no officer, name, rank, headcount, founding date, room, procedure, motive or event. The record never goes inside Traffic Control, so the page is short, and most of it says whose account each line is. Where it says in the Archive's voice something a chapter gives in one character's block, the statement is listed below as chosen. No chapter, Codex entry or `canon_facts` line is edited. Four published pages gain one link each, on words already there. It borrows one filed picture. No image is made and no image prompt is written. Drafted by Fable (Fable 5.2), on a brief from the coordinating session. The figures are for Opus to check (`CLAUDE.md`, *Which model does which work*).

## His direction

**origin: his.** 15 December 2026, verbatim (`intake-2026-12-15-new-material.md`):

> add new characters, locations, lore, chapters, seasons and episodes when Fable has spare capacity

It is a standing direction, and not a ruling on the page below. He has not seen the page. The subject is a fill choice under that direction. The page is also inside the older rule, *When Fable may extend canon lore on its own* (31 October 2026), on all four tests: it is derived from landed chapters and published pages, moves nothing, closes no shadow and gives no remedy, and holds only what a reader of Seasons 1, 3, 5, 6 and 7 has already been told.

The brief's limits, kept: nothing beyond the published pages about why the Dock Seven approach was shut, and nothing about the inquiry; no shut mystery hinted at; nothing a chapter withholds; no generic honorific; only the pronouns the record gives; quotations exact and checked by script; no picture generated.

## Confirmed before drafting

- **No page for it on `origin/main`** at `34cfdc93`. `git ls-tree` held no file under `src/` with *traffic* in its name, and no lore, glossary or Codex page carries the title.
- **No ruling forbids one, and none is about it.** Every line of `story-bible/` with *Traffic Control*, *traffic plan* or *traffic control* was read: `intake-2026-10-04.md` (the draft note for S03E02C01), `intake-2026-12-27-cors-delveyne.md` (*"What Traffic Control did with the margins. It was Traffic Control's decision."*, left in the chapters by that page) and `intake-2026-12-30-dock-seven.md` (one table row). `open-questions.md` does not name it.
- **Only Threshold has a Traffic Control.** A search of `src/` for *Traffic*, *traffic control*, *traffic plan*, *traffic sheet*, *traffic desk* and *controller* found the capitalised name at Threshold alone. The *controller* of S17 is a bonded hall's, on Halcyon. The shut fold approach of S05E03C01 is a relay station's on Shepherd's line, kept shut under her own name. Eden's fold approach has a watch and a Passage oversight. Lúnasa's ring has *"a shared slot-and-traffic office"*. The relay watch *"across the whole theatre's traffic"* is the *Fel Trohen*'s. The band *"kept clear on every cycle"* in S05E02C01 is an unnamed relay station's. None of these is on the page.
- `lib/locked-pages.json` is empty, so none of the four pages that gain a link is locked.

## The file name

`threshold-traffic-control.md`, with the title *Traffic Control*. The name is a function any station might have, and the record already holds other traffic offices that are not this one (above). The neighbouring precedent is Eden's: `eden-certification-office.md` is titled *The Certification Office*, and `eden-detective-bureau.md`, `eden-fold-approach-watch.md` and `eden-passage-oversight.md` are named the same way. The address says whose it is, and the title stays as the chapters have it. `dock-seven.md` took no prefix because its name is already a place's own.

## What was read

In full: `CLAUDE.md`; the `narrative-prose` and `style-critic` skills, and the scope paragraphs of `prose-style.md`; S01E02C03, S01E04C01 and S06E06C01, prose and `canon_facts`; `src/codex/dock-seven-night-watch-addendum-day-52.md`; `src/lore/threshold-station.md`, `dock-seven.md` and `eden-certification-office.md`; Mera Soln's page; `intake-2026-12-30-dock-seven.md` (the form of this note) and the opening of `intake-2026-12-31-halvard-osei.md`.

By `canon_facts` and by passage, found by search (`grep` for *Traffic*, *traffic*, *controller*, *lock margin*, *standing window*, *approach*, *callout*, *surge*, *handoff* and *withdr* across `src/`, `lib/season-backs` and `story-bible/`): S01E03C02 (the model's withdrawal), S01E06C01, S03E01C05, S03E02C01, S03E02C02 and the S03E02 index, S05E00C02, S05E02C01, S05E03C01, S07E07C02 and S15E06C01; Cors Delveyne's page; `src/lore/lights-board.md`, `fel-trohen.md`, `lunasa.md` and `sufficient-cause.md` at the lines found; `lib/content-schema.js` and `src/_includes/lore-entry.njk` for the fields; `lib/storyline-threads.js` and `lib/editions.js` for the tier.

**The tier of each source.** Every chapter drawn on is in Seasons 1, 3, 5, 6 or 7, which `lib/storyline-threads.js` gives to the `tissadelle-arc` thread. That thread names no `tier`. None of the passages drawn on is inside a `tier=` block. Nothing is drawn from Season 8 or from any page tagged for the church-space overlay.

**What a reader of Season 1 may be told.** The page's `revealed_by` is S01E02C03, so its `description` shows under that chapter in *From the Archive*. The `description` names no year, person or event. The `plain:` line names 2826, which is that chapter's own year, and no later one. The body is open, as every Archive page is. It gives the morning of 2831 as a date and a link, in the words `dock-seven.md` already uses, and says nothing of what happened off the dock.

Searched and found empty: whose Traffic Control is, or whom it answers to; where it sits; a name, rank or count for anyone in it; its watches; a definition of its standing window; the form that has the one line; a figure for the cost of a callout; any reason of its own for shutting the approach; any second approach it has shut; any statement that the Dock Seven approach was opened; any statement that it writes the traffic plan or the traffic sheet.

## What each statement on the page rests on

In page order. Statements that are chosen are marked, and are listed again in *Chosen, not ruled*.

| Statement on the page | Rests on |
|---|---|
| Every chapter that turns on Traffic Control is set somewhere else | The `location:` lines of S01E02C03 (Boundary Operations Room), S01E04C01 (the Station Manager's office), S01E06C01 (the Sceir Light) and S06E06C01 (the pilot office and the approach). **Chosen** as the opening line |
| It sets the margins for ships inbound through the sector and holds the approach lanes to the docks | S01E04C01, second `canon_facts` line; S06E06C01, *"The lane is Traffic Control's"*. **Chosen** as a definition; the plural *lanes* is a generalisation from one lane |
| Seen from outside: papers, other desks, one transmission | The whole search. No block is told from inside it |
| It kept the margins and returned to its standing window, on its own authority | S01E04C01, second `canon_facts` line, and Thorne's block: *"That was Traffic Control's to decide and it had decided it."* |
| It shut the Dock Seven approach on its own authority, and opening it is its own too | S06E06C01, first `canon_facts` line, and Arashobal's block: *"Traffic Control had shut the lane on the morning, on its own authority, and Traffic Control would open it."* |
| The review of the advisory was the Station Manager's | S01E04C01, first `canon_facts` line |
| The lane's certification is the Chief Pilot's, on a survey the pilot department flies | S06E06C01, first two `canon_facts` lines |
| The transit windows are stated by a Section Lead of general operations | S03E01C05 and S03E02C01; `dock-seven.md`, *Who Keeps the Watch* |
| An advisory is the survey's to draft and the station's to carry; the shorter route | S01E02C03, Thorne's block. **Chosen** to give it in the Archive's voice and in the present |
| Thorne led the survey; ships due in two days; the advisory's terms | S01E02C03, prose and sixth `canon_facts` line |
| His question to Rook-7, and the answer | S01E02C03, Rook-7's log, quoted exactly |
| On the survey's own certification, direct, the administration copied in the same transmission; *over, not round* | S01E02C03, sixth `canon_facts` line and Rook-7's log |
| Two mornings later, withdrawn in part; the withdrawal by the same route the morning it was made | S01E04C01, Delveyne and Thorne in scene 1, and the second `canon_facts` line |
| Kept for the ships due that week and for ten days after; nothing happened | S01E04C01, scene 1 and the second `canon_facts` line |
| Delveyne could not tell whether it was needed; *"That is what a margin is."* | S01E04C01, scene 1, quoted exactly. **Chosen** to end the paragraph on it |
| Sustained on content, route not sustained | S01E04C01, first `canon_facts` line and Delveyne's response |
| No quarrel with being copied; the one line; twelve days | S01E04C01, scene 1, the first quoted exactly |
| Papers that went round his desk; the controller | S01E04C01, scene 1, quoted exactly |
| That controller is the one person of Traffic Control the record mentions | The whole search. **Chosen** reading: that the controller who rings the station is Traffic Control's |
| Shut on the morning of the Last Stand, mid-autumn 2831; still shut at sixty days; the outer docks working round it | S06E06C01, first `canon_facts` line and Arashobal's block; the timeline entry's `timestamp` |
| The survey on the Chief Pilot's list with no pilot's name against it | S06E06C01, Arashobal's block. See seam 5 |
| The two papers; the four sentences | S06E06C01, second `canon_facts` line and Arashobal's block, the reply quoted exactly |
| Flown that day by High Captain Wender as a relief pilot on the Chief Pilot's list | S06E06C01, third `canon_facts` line |
| The call to Cutter Four, the only transmission | S06E06C01, Wender's block, quoted exactly. **Chosen** reading: that *Traffic* in the call is Traffic Control speaking |
| Her report to the Chief Pilot alone, recommending nothing | S06E06C01, fourth `canon_facts` line |
| Deep winter 2832: no certification, the lane not opened | S07E07C02, Wender's block: *"The approach beyond it was still shut, the Chief Pilot's certification not given"* |
| Two chronometers forty seconds apart; a transaction confirmed on both | `dock-seven.md`; the Day 52 addendum; S01E06C01 |
| Soln's addendum: delay at every handoff; *"as manageable now, but unsafe under surge conditions"* | `dock-seven-night-watch-addendum-day-52.md`, given as her account, since the Codex is valid for its author |
| Thorne to the Lights Board's inspector, spring 2827 | S01E06C01, scene 1, quoted exactly |
| Station time first, then the reference, which was the second clock; both given her the first time; irritated then; read back | S06E06C01, Wender's block. **Chosen** to say that the reference is the second clock, from the two sentences that follow the call |
| The plan built round one window before anyone asked the readings; a point was what it took | S03E01C05, Arashobal; S03E02C01, Shepherd's block |
| Shepherd stated a band; the Starwarden took it and named the cost | S03E02C01 |
| The plan on Arashobal's desk that summer and autumn | S03E01C05 and S03E02C02, each *"returned to the summer traffic plan"*. **Chosen** wording |
| On her handing-over list in the late spring of 2831 | S05E00C02 |
| The administration asked for the approach to be returned to the traffic plan | S06E06C01, second `canon_facts` line |
| The traffic sheet at the turn of the watch, its one line, no name | S06E06C01, scene 3, quoted exactly |

## Kept clear of

- **Why the approach was shut.** The page gives the morning and the authority and no reason. It does not list the reason among the things the record does not hold, since a marked absence there would read as a hint.
- **What happened off the dock.** One link to the timeline entry. No word of the vessel, the witnesses, the accounts or the logged position. The lane's four kilometres from that position are not on the page.
- **The inquiry.** Not named. The administration's paper is given without its clause about the inquiry's people.
- **Wender.** Named as the pilot, in the canon fact's words. Nothing of what she carried onto the approach, the mark on the plot, or the terms her chief of staff set.
- **The outer docks' paper.** One sentence. The forty-three names and the crews' own sentence are on `dock-seven.md`, which the page links.
- **The model.** That it was withdrawn in part, and how the withdrawal travelled. Nothing of what the model was, and no cause for the forty seconds.
- **Viewpoint judgements.** Thorne's twelve years and what the route cost him, Syra's *"people die later and far away"*, Rook-7's standing item and Arashobal's reading of the two papers stay in their blocks.
- No new named person, date, figure, mechanism or protective measure. Nothing against the peaceable present. No second singular exception, nothing ruled unestablished, no designed body, no tier gate, no shut mystery opened. No other writer or work is named.

## Marked absent on the page

Which of the station's chains Traffic Control belongs to, and whom it answers to. Where it sits. How many controllers it has, and any name. Its watches. What its standing window is, and how it stands to the windows a Section Lead states. What happens to an advisory that is returned, and who returns it. What a callout costs. Whether it writes the traffic plan or the traffic sheet. Whether it has shut any other approach. Whether the Dock Seven approach has been opened. In the body, what it made of the two papers of 2831.

Not stated and not marked: its reason for shutting the approach; the Chief Pilot's name in 2831; who held the station administration in 2831; Rook-7's forecast lead of eighteen to twenty-six minutes, which is a statement about Rook-7.

## Chosen, not ruled

Each is **origin: extension**, of the direction above. The first ten say something about the world, each in the Archive's voice from the record's own words; none is a new design. The rest are form. All are his to amend.

| Choice | What was chosen | Note |
|---|---|---|
| What to call it | *the part of Threshold Station*, and never a desk, an office or a room | The record gives it no room and no noun but its name. The coordinating brief's *desk* is not on the page |
| The definition | *sets the margins for ships inbound through the station's sector and holds the approach lanes to its docks* | Two canon facts joined. *Lanes* in the plural goes one step past *"The lane is Traffic Control's"* |
| The two routes | Stated as standing practice, in the present | Thorne's block gives them as what a boundary advisory *was*. See seam 12 |
| *Three things belong to other desks* | The review, the certification and the transit windows, set beside its two decisions | Each is a canon fact. The grouping is the page's |
| The controller | Read as Traffic Control's | Delveyne's sentence does not say whose controller it is |
| *Traffic* in the call | Read as Traffic Control calling the cutter, and as *the only transmission of its own that the record holds* | The chapter gives the line no speaker. *"They gave her the second clock"* follows it |
| The reference | Said to be the second clock | Joined from *"Reference to follow"* and the next sentence |
| Wender and Shepherd named | The pilot of the survey, and the Section Lead who stated the band | Both are canon facts of their chapters, and the Archive is open |
| The plan on Arashobal's desk | *on the desk of the department's Chief Ranger* | She twice *"returned to"* it. Nothing says the plan is hers |
| *The Plan and the Sheet* | A section for two papers the record does not give to Traffic Control | Kept so that a reader does not assume either is its own |
| The opening line | *Every chapter that turns on Traffic Control is set somewhere else* | The Archive speaks of *the chapters* on `dock-seven.md` too |
| *"That is what a margin is."* | Set as a block quotation at the end of the advisory's paragraph | It is Thorne's, in dialogue, and the page says so |
| The witnesses' paper | One sentence, and a link to `dock-seven.md` | To keep the page short |
| Title and file name | *Traffic Control*; `threshold-traffic-control.md` | See *The file name* |
| Category | *Institutions* | As the Certification Office and the Lights Board. No `era`, `galaxy`, `system` or `locationType`, which those pages do not carry either |
| `known` and `known_note` | *specialist*; known at the station, and to the pilots and ships that work its sector | From who writes to it and whom it calls. Under 240 characters |
| `revealed_by` | `s01e02c03` | The first chapter in story order whose prose names it (searched; no chapter of Season 0, S01E00 or S01E01 does). No `revised_by`: the page is new |
| `description` and `plain` | What it is and what it decides, with no later year, person or event | They show under S01E02C03 |
| Tags | `traffic-control`, `threshold-station`, `threshold`, `dock-seven`, `boundary`, `instrument-drift`, `pilot-department`, `star-rangers`, `sol-system`, `institutions` | Threshold Station's set, less `survey-archive`, `constabulary` and `locations`, and less `survey-corps`, since no page says whose it is; `traffic-control`, `pilot-department` and `institutions` added. No thread tag, no tier gate, no `levril` |
| The picture | `chapters/s06e06c01.jpg`, the cutter on the approach, with that chapter's alt less the word *frameless* | It is the one filed picture of traffic that Traffic Control cleared. See *Owed* and seam 16 |
| The order of the page | Its two decisions, the advisory, the one line, the approach, the second clock, the two papers, what is not held | What it decides first, then each case in date order, with the clocks gathered after |
| Links added to four pages | The words *Traffic Control*, once each, on `threshold-station.md`, `dock-seven.md` and the pages of Cors Delveyne and Mera Soln | Each is an extension. Nothing else on those pages is touched, and no *See also* line is added |
| Tense | What stands in the present; dated events in the past | |
| No Union Irish line, no glossary entry | None | The Irish line is a glossary field |

## Figures, for Opus to check

No figure is new. Each is copied, and each sum is shown.

1. **Twelve days.** The advisory went two days before the ships were due (S01E02C03). Traffic Control kept the margins for those ships and for ten days after (S01E04C01). 2 + 10 = 12, which is Delveyne's *"for twelve days"*. The page prints *two days*, *ten days more* and his *twelve days*.
2. **Two mornings.** The model was withdrawn *"two mornings later"* (S01E04C01); Rook-7's withdrawal is of the model *"I filed the night before last"* (S01E03C02). They agree.
3. **The years.** The advisory, late autumn 2826; the review, mid-winter 2826; Thorne on the shore, spring 2827; the band and the plan, summer and early autumn 2828; the handing-over list, late spring 2831; the approach shut, mid-autumn 2831; the sixtieth day, late autumn 2831; still shut, deep winter 2832. The addendum, 2815 UCSD, Late Summer, Day 52. No span of years is computed on the page.
4. **Sixty days.** The page prints *Sixty days later* and *On the sixtieth day*, both from the first `canon_facts` line of S06E06C01. See seam 5 for the survey's own count, which is not printed.
5. **The flight.** The call gives station time as sixteen-oh-six, the report has *"1606 to 1711"*, and the Chief Pilot's slot was at 1600. The page prints only the call.
6. **Quotations checked by script, character for character, against their files:** ten spans on the page, all found (S01E02C03 two, S01E04C01 three, S01E06C01 one, S06E06C01 three, the Day 52 addendum one). The script was shown to fail on a planted error first.

## Seams found and not mended

1. **Margin and window.** The advisory asked for *"conservative lock margins for all inbound harmonic transits"*. What Traffic Control went back to is *"its standing window"*. Whether the two are one quantity under two names, or a margin kept inside a window, is not said. The page uses each word where its source does.
2. **Whose window.** In 2826 Traffic Control returns to *its* standing window on its own authority. In 2828 the transit windows are a Section Lead's to state, on the Survey's readings, and the station's traffic plan takes the window it is given (S03E01C05, S03E02C01). The presiding Starwarden says the corridor *"had been flown on the forty-minute window for eleven years without incident"*, which reaches back over the twelve days of 2826. All of it can stand if the standing window and the stated window are two things. No page says so. Marked absent.
3. **Withdrawn, or withdrawn in part.** S01E03C02 has Rook-7's two-source boundary model *"withdrawn"*, whole, in its `canon_facts` and in the log. S01E04C01 has Thorne say *"Withdrew in part"* and its `canon_facts` say *"partial withdrawal of the model under the advisory"*. The advisory rested on the coupled model of S01E02C03, of which the two-source model may be one part. S01E03C02 does not say that the withdrawal was sent to Traffic Control; only S01E04C01 does. The page follows S01E04C01.
4. **The callouts.** `dock-seven.md`, published yesterday, marks absent *"Whether the watch still calls both clocks aloud at a docking"*. Thorne says in the spring of 2827, *"We manage it with a callout on every transaction"* (S01E06C01), and in 2831 a cutter is given both clocks and reads both back (S06E06C01). Who makes the callout also differs: the night watch in Soln's addendum of 2815, *we* in 2827, Traffic in 2831. And in 2826 a Principal says the station has one time, and the watch log takes one reading (S01E01C04). This page says what each source says. The absence on `dock-seven.md` is about the watch, and may still hold; whether to narrow it is left to Opus.
5. **Sixty days, or since the second day.** The first `canon_facts` line of S06E06C01 has the survey on the pilot department's list *"for sixty days"*, and Wender asks why it is *"sixty days unflown"*. Arashobal's block has it on the Chief Pilot's list *"since the second day"*. The page gives no count for the survey.
6. **Morning, or day.** Arashobal's block has the lane shut *"on the morning"*. The `canon_facts` line has *"on the day of the closure"*, where *the closure* is the event off the dock, and could be misread as the approach's own. The page says *on the morning of the Last Stand*.
7. **Harmonic transits and a sea lane.** In 2826 Traffic Control is advised about ships inbound on harmonic transits through *"the sector"*. In 2831 it gives a cutter nine legs over shallow water to a dock. The record does not say how a hull off a harmonic corridor comes to a shore station's docks; `dock-seven.md` already marks absent what berths there, and how. The page states both and joins neither.
8. **Traffic Control, the Operations Desk and general operations.** Soln's addendum is the Operations Desk's, and reports Traffic Control's view as another body's. A Lights Board notice of 2827 comes to *"the station's operations desk"* (S01E06C01). The traffic plan lies with the general operations department's Chief in 2828 and 2831. How the three stand to each other is not said (see also seam 7 of `intake-2026-12-30-dock-seven.md`). Marked absent as *which of the station's chains it belongs to*.
9. **Whose plan.** The administration asks the High Captain's office for the lane *"back in the traffic plan"*, and the office answers that the lane is Traffic Control's. Nothing says who writes the plan. Marked absent.
10. **Only the Codex names it.** `threshold-station.md` has *"the Codex's own filings name a Maintenance Division, an Operations Desk, Traffic Control, a Records Vault"*. Four chapters name Traffic Control too, three of them in `canon_facts`. The sentence is true as far as it goes. Only the link is added.
11. **Whose words.** Cors Delveyne's page gives *"Traffic Control has one line for where a paper comes from"* in the Archive's own voice. The chapter gives it as his speech, and this page quotes it as his. `dock-seven.md` likewise gives Traffic Control's view of the delay in the Archive's voice, where its only source is Soln's Codex filing; this page gives it as her account.
12. **A rule, or one officer's knowledge.** The two routes for a boundary advisory are in Thorne's block alone, as things he knew after twelve years in the Corps. Rook-7's answer, that an advisory *"could also be returned"*, does not say by whom. No protocol on a page states either route. The page gives them in the Archive's voice (chosen) and marks the return absent.
13. **Station Manager, and station administration.** In 2826 the Station Manager is Delveyne, and the chapters use *the administration* and *this office* for his desk. In 2831 the paper is *"from the station administration"*, with no name (`intake-2026-12-27-cors-delveyne.md` already notes it). The page uses each chapter's own word.
14. **One controller.** Delveyne's *"a controller who has learned which one to ring"* is one person, and Wender's *"They gave her the second clock"* is plural. Nothing follows from it. No count is on the page.
15. **A lower-case use.** Rook-7's log in S01E02C03 has *"sufficient lead time for traffic control advisories"*, uncapitalised, eight lines above the capitalised name.
16. **The borrowed picture.** The chapter's own alt calls the canopy *frameless*; the frame shows a thin dark edge to it. The alt on the new page leaves the word out and is otherwise the chapter's. The picture is of a person, on a page about an office the record never shows.

## The two critic passes

- **From the reader's seat** (the `benevolent-critic` first pass, run by the drafter). The page closes nothing the chapters leave open. It gives no reason for the lane's shutting, and it does not offer the familiar word *traffic control* as if it settled what this one is: its second paragraph says the record sees it only from outside, and its last section says what is not held. Debts: none new.
- **Line by line** (the `style-critic` scan against `src/lore/*.md`). No dash, no denial-then-assertion pair, no hedged simile, one *-ly* adverb. Sentence length is at the lore baseline (median 16 words against 17). *Eleven* does not appear. Two repetitions were varied (*the approach was still shut*, and the margins' ten days, which the page first said twice).

## Owed

- **A picture of its own, if he wants one.** `CLAUDE.md` gives an institution an emblem card, and the card's epithet lines are authored and not derived. The borrowed frame stands until then. A card or a new picture is Opus's. No picture is generated and no prompt is written here.
- **The callouts on `dock-seven.md`** (seam 4): whether its marked absence should now be narrowed to the watch's own callouts. A clarification, for Opus.
- **The chapters' `related:` lists** do not name the page, since no chapter is edited. *From the Archive* will show it under S01E02C03 through `revealed_by`, and *In the chapters* will list the six chapters the page cites.
- **More links, if wanted.** The second mention on `dock-seven.md` and the plain *traffic plan* on that page are left as they are.
- `scripts/ruling-check.py` and `scripts/revelation-ledger.js --check` were run on this change.

## Where it lands

- `src/lore/threshold-traffic-control.md` (new).
- `src/lore/threshold-station.md`, `src/lore/dock-seven.md`, `src/characters/cors-delveyne.md`, `src/characters/mera-soln.md` (one link each).
- `story-bible/intake-2026-12-31-traffic-control.md` (this note).
- `changelog.d/2026-12-31-traffic-control.md`.
