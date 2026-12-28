### Fixed

- **The contents of every season book number every episode** (`lib/season-epub.js`, `test/season-epub.test.js`, 2026-12-28, after Dermot found it in the *Founding Era* book). An episode with one chapter was listed as *4. Counted*, straight after the numbered chapters of the episode before, and read as one more of them. It is now *Episode 4: Counted*. An episode with several chapters keeps its heading and its numbered list.
