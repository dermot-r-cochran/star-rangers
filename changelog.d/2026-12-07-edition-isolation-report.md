### Added

- **An isolation report for every edition** (`scripts/check-edition-isolation.js`, in `npm test`, 2026-12-07, Opus, at Dermot's *"Yes, as recommended"* to the review of editions and tiers). It fails if a chapter an edition carries links to a page the edition leaves out. For each edition it reports how many other links from carried pages lead to left-out pages. The lower tiers stay chosen page by page, so those links are reported and not driven to zero. Intake: `story-bible/intake-2026-12-07-edition-cast.md`.
