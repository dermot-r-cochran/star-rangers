"use strict";
// "People, places and words": the short list at the back of a season's book
// (lib/season-epub.js). Dermot, 28 December 2026: "Add it to every book",
// after a hand-made sample for Season 11.
//
// Written by hand, one file a season (lib/season-backs/sNN.md), and never
// taken from the character pages, which say how things end. The list says who
// or what a thing is when a reader first meets it, and gives nothing away.
//
//   ## A group heading
//   - **Name**: One or two short sentences.
//
// scripts/check-season-backs.js holds the lists to the chapters.

const fs = require("fs");
const path = require("path");

const DIR = path.join(__dirname, "season-backs");
const backFile = (season, dir = DIR) => path.join(dir, `s${String(season).padStart(2, "0")}.md`);

// [{ heading, entries: [{ term, text }] }]. Anything else in the file is an
// error, so that nothing is dropped from a book without a word.
function parseSeasonBack(raw) {
  const groups = [];
  String(raw).replace(/\r\n/g, "\n").replace(/<!--[\s\S]*?-->/g, "").split("\n").forEach((line, i) => {
    if (!line.trim()) return;
    const heading = line.match(/^## (.+)$/);
    const entry = line.match(/^- \*\*(.+?)\*\*: (.+)$/);
    if (heading) groups.push({ heading: heading[1].trim(), entries: [] });
    else if (entry && groups.length) groups[groups.length - 1].entries.push({ term: entry[1].trim(), text: entry[2].trim() });
    else throw new Error(`season-back: line ${i + 1} is neither a heading nor an entry: "${line}"`);
  });
  const empty = groups.find((g) => !g.entries.length);
  if (empty) throw new Error(`season-back: no entries under "${empty.heading}"`);
  return groups;
}

// The season's list, or null where it has none.
function seasonBack(season, dir = DIR) {
  const file = backFile(season, dir);
  return fs.existsSync(file) ? parseSeasonBack(fs.readFileSync(file, "utf8")) : null;
}

module.exports = { parseSeasonBack, seasonBack, backFile };
