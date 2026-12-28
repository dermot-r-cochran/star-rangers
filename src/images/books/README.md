# Season book covers

One cover per season, `sNN.jpg`, 1000 by 1500. `lib/season-epub.js` puts it at the front of that season's EPUB. A season with no file here still gets its book, without a cover.

Each is the season's first chapter picture with the title under it, or lettering alone where the season has no pictures yet. The titles match `TITLES` in `lib/season-epub.js`: change both together. After writing a cover, tag it with `scripts/tag-provenance.js`.
