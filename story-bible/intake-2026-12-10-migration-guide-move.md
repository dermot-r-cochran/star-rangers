# Intake, 10 December 2026: the migration guide moves to the Story Engine

Unpublished. Nothing here reaches `src/`.

## His messages, verbatim

1. *"Does that Migration Guide belong inside the Glossary or the Story Engine and Journal section?"* Asked after PR #2569 labelled the guide as the editor's reference.
2. *"Yes, move it"*. This answered the recommendation to move the guide to the Story Engine with a redirect at the old address, and to give Union Irish its own glossary entry so the *In Union Irish* label stays in-world (`origin: accepted`; the alternatives were the ones his own question named, the Glossary or the Story Engine and Journal section).

## Why the Story Engine

The Story Engine's own intro calls it the part of the site that is not the record's account of itself: how the story is put together, what its working words mean, and why decisions went the way they did. The guide is the editor's terminology reference, with dated rulings, so it belongs there. It does not belong in the Glossary, which is the Archive's in-world voice. It does not belong in the Journal either, because the Journal holds dated essays and the guide is a reference that keeps changing.

## What was done

- `src/lore/glossary/canonical-glossary-and-migration-guide.md` moved to `src/story-engine/canonical-glossary-and-migration-guide.md`. Its layout is `base.njk`, not `lore-entry.njk`, so it is no longer in the `lore` collection and no longer carries `plain`, `known`, `category` or tags. The Story Engine index links it.
- The old address `/lore/glossary/canonical-glossary-and-migration-guide/` is a redirect stub (`src/story-engine/migration-guide-redirect.njk`), modelled on the chapter aliases. It carries a `#fragment` across, so `#union-irish` and the Angel register-rule anchor still land.
- **New glossary entry: `src/glossary/union-irish.md`.** Its definition is the guide's, minus the attribution and the editorial sentence. The *In Union Irish* label in `src/_includes/glossary-entry.njk` now links there. Its own Irish line, *Gaeilge an Aontais*, "the Irish of the Union", is a new coinage (`origin: extension` of the language-design rules). It follows the language-design rules (translate where the English coined; standard spelling) and is his to overrule. It carries the children's tier tag because every children's-tier glossary entry's label links it.
- `origin: extension` of the same rule (the Archive's in-world voice): three in-world links now point at matching glossary entries, not the guide: *incarnated avatar* (Mediarch) to Avatar, *compact-dimension split* (The Scope of Physical Law) to Compact Dimensions, and *canonical terms* (The Archive) to the Glossary index. The other links were relinked to the new address. The in-world pages that still link out to the editor's guide are listed in the PR.
- Living docs updated: `CLAUDE.md`, `src/lore/README.md`, `src/glossary/README.md`, `.claude/agents/mechanical.md`, `llms.txt`. Dated story-bible files keep the old path as written.
