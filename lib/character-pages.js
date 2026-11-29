"use strict";

// lib/character-pages.js — which character page a POV id belongs to.
//
// A `::: pov <id>` block names a character by front-matter `id`, which is
// not always the page's filename (id "tissadelle" lives in
// tissadelle-shepherd.md), and a page may also answer to other ids
// (`pov_ids:`, since 2026-10-10: "krast" for maren-solveig-krast and the
// like). This reads src/characters/ once and maps every such id, lower-cased,
// to the page's prefix-free URL and its portrait fields. Used by
// src/_data/scenePovPages.js for the scene-POV pages and by the chapter
// renderer (lib/markdown-containers.js) to link each POV header to its
// character page (Dermot, 2026-11-29: *"Each scene should have a link to the
// character page for the POV character or characters"*). An id with no page
// yields nothing, and the header stays plain text.

const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");
const { ownPortrait } = require("./character-image");

const CHARACTERS_DIR = path.join(__dirname, "..", "src", "characters");

function loadCharacterPages(dir = CHARACTERS_DIR) {
  const map = new Map();
  for (const entry of fs.readdirSync(dir)) {
    if (!entry.endsWith(".md") || entry === "index.md" || entry === "README.md") continue;
    const { data } = matter(fs.readFileSync(path.join(dir, entry), "utf8"));
    if (!data.id) continue;
    const record = {
      // A borrowed picture is not a portrait (lib/character-image.js).
      image: ownPortrait(data.image),
      imageAlt: data.image_alt || null,
      url: `/characters/${entry.replace(/\.md$/, "")}/`,
    };
    map.set(String(data.id).toLowerCase(), record);
    for (const alias of Array.isArray(data.pov_ids) ? data.pov_ids : []) {
      if (alias) map.set(String(alias).toLowerCase(), record);
    }
  }
  return map;
}

module.exports = { CHARACTERS_DIR, loadCharacterPages };
