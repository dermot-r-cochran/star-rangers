# Intake, 10 December 2026: the Archive's voice on lore and glossary pages

Unpublished. Nothing here reaches `src/`.

## His messages, verbatim

1. *"Is the glossary handled in the same way as the lore or the archive - it seems to include real world dates and editorial notes?"* Asked over a screenshot of the Union Irish entry on the Canonical Glossary and Terminology Migration Guide.
2. *"Yes, open the PR"*. This answered the proposal to move the attributions out of the lore and glossary pages and to label the migration guide as an editorial reference (`origin: accepted`; the wording names that one proposal and no alternatives).

## What was found

- The glossary collection (`src/glossary/`) and the lore follow the rule of 18 September 2026: the Archive's in-world voice, UCSD dates, nobody from our century named. Provenance goes in `story-bible/intake-*.md` and the CHANGELOG.
- The page in the screenshot is not part of that collection. It is the standalone migration guide (`src/lore/glossary/canonical-glossary-and-migration-guide.md`), one of the pages allowed to speak about the author. It carried real-world ruling dates and his name, but it opened in the Archive's voice with an in-world image, so a reader could not tell which voice it was in.
- The rule had slipped on pages written on 8 and 9 December, and in a few earlier places: verbatim attributions in `src/glossary/avatar.md`, `champions-heroes.md`, `levril.md`, `src/lore/cosmic-cascade.md` and `levrils.md`; a Provenance section with real dates and his name in `src/lore/lunasa.md`; and image alt texts naming his photographs in `src/lore/the-shape-of-a-life.md`, `climate-repair-and-terraforming.md`, `the-thin-inheritance.md` and `weather-on-other-worlds.md`.

## What was done

The move and the label are `origin: accepted` (his *"Yes, open the PR"*). How they were carried out, below, is `origin: extension` of the 18 September 2026 rule that lore and glossary pages keep the Archive's in-world voice and name nobody from our century.

- The attributions were removed and the in-world wording left as it was. The verbatim rulings are already kept in `intake-2026-12-08-levril-celestial-channels.md` and `intake-2026-12-09-universe-structure-formtype.md`. Lúnasa's provenance is kept in `intake-2026-11-13.md` and `intake-2026-11-19.md`. No canon changed.
- The migration guide now opens with an *Editor's reference* note that says it is written by the story's editor, not by the Archive, and points to the Glossary for the Archive's definitions. The in-world opening line, the hero image and the note about GitHub Pages settings are gone, and its `plain:` and `known_note` lines say *editor's* in place of *the Archive's*. Its dated rulings and his name stay, because that is what the page is for. The image file stays: the Glossary index still uses it.
