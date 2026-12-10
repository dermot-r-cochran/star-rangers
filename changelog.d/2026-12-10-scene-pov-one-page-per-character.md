### Fixed

- The church-space build failed on 10 December with a duplicate page: S18E07C01 scene 2 has two Ailbhe blocks, the second marked `tier=contemplative`, and on a contemplative build each became its own scene-POV page at the same address. `src/_data/scenePovPages.js` now joins a character's blocks within a scene into one page, in reading order, so the contemplative editions show Ailbhe's whole view of the scene and the lower tiers show her first block as before. `test/scene-pov-pages.test.js` checks the default and church-space builds for duplicate addresses.
