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
- **The in-world passages, ledgered.** Each world-fact block on the page was checked against the lore and glossary for a page that already states it, by opening the candidate page rather than trusting a keyword match. **origin: extension** (the rule: keep in-world facts in lore, as the migration-guide move kept Union Irish in the glossary).
  - **Moved verbatim, home clear.** Each leaves a one-line pointer on the Story Engine page.
    - *What a cross-species call looks like* (three paragraphs). Moved to `src/glossary/xenolinguistics.md`, *A call across species*, beside *No universal translator*.
    - Displays, holograms, light, and expertise at a plain table. Moved to `src/lore/environmental-technology-design.md`, *Displays and Light*.
    - *Why so much of this record looks old*. Moved to the same page.
    - The holodeck account and *What does the work instead*. Moved to `src/lore/performers-and-generated-work.md`, *The Walk-In Room*, which already cited both.
    - *Cold sleep* and its fences. Moved to `src/lore/the-generation-ark-era.md`, *Cold Sleep*, the sublight era it belongs to.
  - **Already held elsewhere, left on the page, links re-pointed to the holder.**
    - The universal translator: Xenolinguistics.
    - The central oracle mind: Orbital Compute Complexes, *What They Do Not Hold*.
    - The synthetic star and the chatty assistant: Performers and Generated Work, and Environmental Technology and Design.
    - The AI in the glasses: Smart Pet.
    - The metaverse: Performers and Generated Work, *What the Rig Costs*.
    - The human frame and the closed list: Krenyi, *The Nearest Frame Is the Strangest*; Humans; and Cross-Biosphere Taxonomy, *Frames*.
    - Likenesses to Earth animals: Cross-Biosphere Taxonomy, *A Likeness Belongs to Whoever Sees It*.
    - Panspermia: Cross-Biosphere Taxonomy.
    - Transfusion: Krenyi.
    - Ray guns: Frontier Corps.
    - The fusion ceiling, FTL, teleportation, quantum computing, ghosts, dreams, gods and magic: their own pages.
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
- **Other things put to him.**
  - `src/lore/the-archive.md` says the Archive lists what it refuses to carry "in its own voice", linking this page, which is now out-of-world.
  - The page's image, `src/images/lore/what-the-record-refuses.jpg`, now shows on no page. Its church-space plate was withdrawn, because plates show lore, character and codex pages only.
- Eight `related:` entries named the page by title, and no longer resolve. Each was dropped, or replaced by the page that holds the fact: Plainmark to Xenolinguistics, Virtual Reality to Performers and Generated Work. That includes four Season 4 chapters (s04e00c02, s04e02c01, s04e03c02, s04e06c01).
- Living docs updated: `CLAUDE.md` (three places) and the `scripts/set-readouts.py` comment. Dated story-bible and changelog files keep the old path as written.
