#!/usr/bin/env node
"use strict";
// Holds each season's "People, places and words" (lib/season-backs/sNN.md) to
// its chapters. An error: a list that does not parse, a name given twice, a
// name or word the season's chapters never use (a passage above the general
// tier does not count, since the main site's book leaves it out), a link, or
// an entry over 45 words. A warning only: a viewpoint character the list
// leaves out, or a season with no list, so that a new chapter never fails for
// want of one. A viewpoint whose name would give something away is named in a
// comment in its list, <!-- Left out on purpose: Name (why) -->, and not
// warned about. Usage: node scripts/check-season-backs.js [season ...]

const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");
const { seasonBack, backFile } = require("../lib/season-back");
const { parsePovInfo, povTierVisible } = require("../lib/markdown-containers");
const { povButtonName } = require("../lib/pov-button-name");

const SEASONS = path.join(__dirname, "..", "src", "seasons");
const plain = (s) => s.normalize("NFC").replace(/[\u2018\u2019]/g, "'").replace(/[*_]/g, "").replace(/\[([^\]]+)\]\([^)]*\)/g, "$1").replace(/\s+/g, " ").toLowerCase();

// The words a reader of the general tier sees, and the viewpoints among them.
function readSeason(code) {
  const files = fs.readdirSync(path.join(SEASONS, code), { recursive: true }).filter((f) => /s\d+e\d+c\d+\.md$/.test(f));
  const text = [], povs = new Set();
  for (const f of files) {
    const { data, content } = matter(fs.readFileSync(path.join(SEASONS, code, f), "utf8"));
    text.push(data.title || "", data.location || "", data.timestamp || "");
    let hidden = false;
    for (const line of content.replace(/<!--[\s\S]*?-->/g, "").split(/\r?\n/)) {
      const fence = line.match(/^:{3,}\s*(.*)$/);
      if (!fence) { if (!hidden) text.push(line); continue; }
      const info = /^pov\s/.test(fence[1]) ? parsePovInfo(fence[1]) : null;
      hidden = Boolean(info) && !povTierVisible(info.tier, "general");
      if (info && !hidden) {
        const pov = (data.povs || []).find((p) => String(p.id).toLowerCase() === info.id.toLowerCase());
        povs.add(povButtonName((pov && pov.label) || info.id));
      }
    }
  }
  return { chapters: files.length, text: plain(text.join("\n")), povs };
}

const errors = [], warnings = [];
let entries = 0, lists = 0;
const asked = process.argv.slice(2).map((n) => `s${String(n).replace(/^s/, "").padStart(2, "0")}`);
for (const code of fs.readdirSync(SEASONS).filter((d) => /^s\d+$/.test(d) && (!asked.length || asked.includes(d)))) {
  const season = readSeason(code);
  if (!season.chapters) continue;
  let groups;
  try { groups = seasonBack(Number(code.slice(1))); } catch (e) { errors.push(`${code}: ${e.message}`); continue; }
  if (!groups) { warnings.push(`${code}: no list yet`); continue; }
  lists += 1;
  const onPurpose = [...fs.readFileSync(backFile(code.slice(1)), "utf8").matchAll(/<!-- Left out on purpose: (.+?) \(/g)].map((m) => plain(m[1]));
  const seen = new Set(), listed = [];
  for (const { term, text } of groups.flatMap((g) => g.entries)) {
    entries += 1;
    const name = plain(term);
    if (seen.has(name)) errors.push(`${code}: "${term}" is listed twice`);
    seen.add(name);
    listed.push(name);
    if (!season.text.includes(name) && !season.text.includes(name.replace(/^(the|an?) /, "")) && ![...season.povs].some((p) => plain(p) === name)) errors.push(`${code}: the chapters never say "${term}"`);
    if (/\]\(|<|https?:/.test(term + text)) errors.push(`${code}: "${term}" holds a link or markup`);
    if (text.split(/\s+/).length > 45) errors.push(`${code}: "${term}" is over 45 words`);
  }
  for (const pov of season.povs) {
    if (onPurpose.includes(plain(pov))) continue;
    const words = plain(pov).replace(/^(the|an?) /, "").split(/[ -]+/);
    if (!listed.some((l) => words.some((w) => w.length > 2 && l.split(/[ ,-]+/).includes(w)))) warnings.push(`${code}: viewpoint "${pov}" is not in the list`);
  }
}
warnings.forEach((w) => console.warn(`warning: ${w}`));
errors.forEach((e) => console.error(`ERROR: ${e}`));
console.log(`season backs: ${lists} list(s), ${entries} entries, ${errors.length} error(s), ${warnings.length} warning(s).`);
process.exitCode = errors.length ? 1 : 0;
