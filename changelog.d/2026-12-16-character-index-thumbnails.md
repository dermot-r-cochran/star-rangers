### Fixed

- **Broken thumbnails on the Characters index** (`src/characters/index.md`, 2026-12-16, Opus; reported by Dermot). A character page that borrows its picture from a lore, chapter, glossary or codex page showed it on the page itself, but the index looked for it in the portraits folder, so 25 pictures were missing there. The index now finds them the way the page does, and a test covers it.
