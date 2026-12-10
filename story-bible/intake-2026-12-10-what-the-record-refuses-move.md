# Intake, 10 December 2026: What the Record Refuses moves to the Story Engine

Unpublished. Nothing here reaches `src/`.

## His messages, verbatim

1. He asked whether `https://fianilchruinne.com/lore/what-the-record-refuses/` belongs in Lore or the Story Engine.
2. *"Yes, move it"*. This answered the recommendation to move it to the Story Engine, the same day as the migration guide (`intake-2026-12-10-migration-guide-move.md`). **origin: accepted.** The alternative offered was to keep it in Lore.

## Why the Story Engine

The page speaks out of character. It opens *"This is hard science fiction with one licensed deviation"* and catalogues the conveniences of popular soft science fiction that the setting declines. That is the design stance behind the setting, and the Story Engine describes itself as the part of the site that says why decisions went the way they did. Its own closing note already said it spoke "partly from outside the fiction".

## What was done

- `src/lore/what-the-record-refuses.md` moved to `src/story-engine/what-the-record-refuses.md`. Its layout is now `base.njk`, so it is out of the `lore` collection and drops `plain`, `known`, `category`, tags and its image. It has an out-of-world banner, and its closing note now says where it sits. The Story Engine index links it.
- The old address is a redirect stub (`src/story-engine/what-the-record-refuses-redirect.njk`) modelled on the migration guide's. It carries a `#fragment` across, so `#and-the-ladder-itself-is-refused` still lands.
- **The in-world passages, ledgered.** Each world-fact block on the page was checked against the lore and glossary for a page that already states it. The homes marked *opened* below were read; the rest are the page's own citations, not re-read in this pass. **origin: extension** (the rule: keep in-world facts in lore, as the migration-guide move kept Union Irish in the glossary).
  - **Moved verbatim, home clear.** Each leaves a one-line pointer on the Story Engine page.
    - *What a cross-species call looks like* (three paragraphs). Moved to `src/glossary/xenolinguistics.md`, *A call across species*, beside *No universal translator*.
    - Displays, holograms, light, and expertise at a plain table. Moved to `src/lore/environmental-technology-design.md`, *Displays and Light*.
    - *Why so much of this record looks old*. Moved to the same page.
    - The holodeck account and *What does the work instead*. Moved to `src/lore/performers-and-generated-work.md`, *The Walk-In Room*, which already cited both.
    - *Cold sleep* and its fences. Moved to `src/lore/the-generation-ark-era.md`, *Cold Sleep*, the sublight era it belongs to.
  - **Already held elsewhere, left on the page, links re-pointed to the holder.**
    - The universal translator: Xenolinguistics (opened).
    - The central oracle mind: Orbital Compute Complexes, *What They Do Not Hold* (opened).
    - The synthetic star and the chatty assistant: Performers and Generated Work, and Environmental Technology and Design.
    - The AI in the glasses: Smart Pet.
    - The metaverse: Performers and Generated Work, *What the Rig Costs* (opened).
    - The human frame and the closed list: Krenyi, *The Nearest Frame Is the Strangest*; Humans; and Cross-Biosphere Taxonomy, *Frames* (all opened).
    - Likenesses to Earth animals: Cross-Biosphere Taxonomy, *A Likeness Belongs to Whoever Sees It* (opened).
    - Panspermia: Cross-Biosphere Taxonomy, *It Goes Deeper Than Ancestry* (opened).
    - The water world: Pelagene Littoral, whose *sea* and *salinity* are filed as translations (opened).
    - Transfusion: Krenyi, *What a Krenyi Body Does With Foreign Material* (opened), which also names the interbreeding refusal.
    - Ray guns: Frontier Corps, *nothing that could be honestly called a weapon of war* (opened).
    - The fusion ceiling, FTL, teleportation, quantum computing, ghosts, dreams, gods and magic: the pages the Story Engine page cites for them (not re-read). Two links whose claim those pages did not visibly state (*prayers are not answered by the cosmology*; *humans never adopted it*) point at the new address instead.
  - **No lore home yet, left on the Story Engine page, home put to him.**
    - *And the ladder itself is refused*, with minds unranked and war never assumed. Humans, Cerebraun and Krenyi link its anchor.
    - *The feed is refused*.
    - *The interfertile alien*, with cross-species attraction.
    - *The force field*.
    - The psionics distinctions.
    - The full definition of empathy. Humans and Krenyi hold the short form.
    - The inner-world paragraph.
    - *Standing upright is not the same claim as being humanoid*, the Caomhari and Dryad projections, and *no archetype requiring it*.

    Each of these mixes stance and fact, often in a trope's own vocabulary. Moving it verbatim would carry out-of-world words into the Archive's voice, and carving the facts out would be rewording, which is a canon change. The links to them point at the new address meanwhile.
- **One forced clarification in moved text.** *The Walk-In Room* said the rig's cost was "a different page's subject"; it now sits on that page, so it reads "the section above's subject".
- **Other things put to him.**
  - `src/lore/the-archive.md` says the Archive lists what it refuses to carry "in its own voice", linking this page, which is now out-of-world.
  - The page's image, `src/images/lore/what-the-record-refuses.jpg`, now shows on no page. Its church-space plate was withdrawn, because plates show lore, character and codex pages only.
- Eight `related:` entries named the page by title, and no longer resolve. Each was dropped, or replaced by the page that holds the fact: Plainmark to Xenolinguistics, Virtual Reality to Performers and Generated Work. That includes four Season 4 chapters (s04e00c02, s04e02c01, s04e03c02, s04e06c01).
- Living docs updated: `CLAUDE.md` (three places), the `scripts/set-readouts.py` comment, and the living story-bible briefs (the species, contact, language, starship and civilian-dress design docs, `sentience-and-sapience-grades.md`, `story-bible-summary.md`, `images.md`); `starship-design.md`'s *Technology does not announce itself* now cites Environmental Technology and Design. Dated story-bible and changelog files keep the old path as written.

## His ruling on the open points, verbatim

3. *"Approved as recommended"*, answering the eight points in PR #2588's body. **origin: accepted.** #2588 merged, and a follow-up PR carried out points 1 to 7:
   - the ladder block and the feed moved to Civilisation Comparison;
   - the interfertile paragraph moved to Krenyi;
   - the force field moved to the Safety Corps;
   - out-of-world phrases in the moved text were trimmed;
   - the Archive and Membrane Shadows clarifications were made;
   - the sealed-store picture now sits inline in *No Ladder Between Peoples*;
   - the plain lines were extended;
   - two Season 4 chapters list Environmental Technology Design.

   The psionics distinctions, the full empathy definition, the inner-world paragraph and the humanoid-frame refinements stay on the Story Engine page, as recommended. The 48 in-world files that still link there mostly cite it as a whole, in *See also*.
