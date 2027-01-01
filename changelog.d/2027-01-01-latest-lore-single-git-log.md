### Changed

- **Local builds no longer start a git process for every lore page** (`src/_data/latestLore.js`, `lib/last-commit-dates.js`, 2027-01-01, Opus). The homepage's *Newest* pick needs each lore page's last commit time and asked git for them one page at a time, which took 342 of 365 seconds in a dry run on the Windows desktop. One `git log` pass now answers for every page, with the same dates as before, merges, renames and shallow clones included. `test/last-commit-dates.test.js` checks that against git itself.
