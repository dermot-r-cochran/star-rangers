#!/usr/bin/env node
// EACH EDITION READABLE IN ISOLATION (Dermot, 7 December 2026, verbatim
// "make sure each edition is readable in isolation"; the next-improvement
// review the same day, ruled "Yes, as recommended" - story-bible/
// intake-2026-12-07-edition-cast.md).
//
// For every registered edition, walks the pages it carries and the links in
// them, and counts the links that lead to a page the edition leaves out.
//
//   FAILS when a chapter the edition carries links to a page it leaves out,
//   or names a witness whose page it leaves out. The story itself must read
//   whole on every edition; since A CHAPTER CARRIES ITS CAST
//   (lib/content-filter.js) that holds, and this keeps it held.
//
//   REPORTS, per edition, the other links to left-out pages, by the kind of
//   page they start from (character, lore, glossary, codex, timeline,
//   journal). These are not failures. By the same day's ruling (option A) the
//   lower tiers stay chosen page by page: such a link leads to the page on the
//   domain that carries it, or on the children's editions reads as plain text
//   (lib/unlink-excluded.js). The count is here so the edge is visible, not
//   so it is driven to zero.
//
// A link into a tier-gated thread is neither: it leads to the thread's own
// home and is the tier gate working (CLAUDE.md, the tier gate).
//
// Part of `npm test`. No arguments; `--list` prints every reported link.

"use strict";

const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");

const { allEditions } = require("../lib/editions");
const { isContentIncluded } = require("../lib/classify-content");
const { getRelatedContentUrls, editionCarriesAllReference, isTierExcluded } = require("../lib/content-filter");

const REPO = path.join(__dirname, "..");
const SRC = path.join(REPO, "src");
const CONTENT_DIRS = ["characters", "seasons", "lore", "glossary", "codex", "timeline", "journal"];
const LINK = /\/star-rangers(\/(?:characters|seasons|lore|glossary|codex|timeline|journal)\/[a-z0-9\-/]*?)\/?(?=[#?)"'\s]|$)/gi;

function walk(dir, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, out);
    else if (entry.name.endsWith(".md") && entry.name !== "README.md" && entry.name !== "index.md") out.push(full);
  }
  return out;
}

const rel = (file) => path.relative(REPO, file).split(path.sep).join("/");

// The same URL scripts/check-children-glossary.js and validate-content.js give a file.
function urlFor(file, data) {
  if (data.permalink) {
    const p = String(data.permalink);
    return p.startsWith("/") ? p : `/${p}`;
  }
  let url = "/" + path.relative(SRC, file).split(path.sep).join("/");
  url = url.replace(/\.md$/, "");
  if (!url.endsWith("/")) url += "/";
  return url;
}

// A deploy's filter, built from the edition's own lists (the shape
// lib/content-filter.js's getContentFilter builds from the env).
function filterFor(edition) {
  const lower = (list) => (Array.isArray(list) ? list : []).map((s) => String(s).trim().toLowerCase()).filter(Boolean);
  const characters = lower(edition.characters);
  const topics = lower(edition.topics);
  const threads = lower(edition.threads);
  const filter = {
    characters,
    topics,
    threads,
    tagMatches: new Set([...characters, ...topics, ...threads]),
    active: characters.length > 0 || topics.length > 0 || threads.length > 0,
    tier: edition.tier,
    referenceComplete: editionCarriesAllReference(edition)
  };
  filter.relatedUrls = getRelatedContentUrls(filter);
  return filter;
}

function main() {
  const list = process.argv.includes("--list");
  const pages = CONTENT_DIRS.flatMap((d) => walk(path.join(SRC, d))).map((file) => {
    const { data, content } = matter(fs.readFileSync(file, "utf8"));
    const url = urlFor(file, data);
    return { file, content, kind: rel(file).split("/")[1], url, data: { ...data, page: { inputPath: "./" + rel(file), url } } };
  });
  const byUrl = new Map(pages.map((p) => [p.url, p]));
  const characterPageById = new Map();
  for (const p of pages) {
    if (p.kind !== "characters") continue;
    const id = String(p.data.id || path.basename(p.file, ".md")).toLowerCase();
    if (!characterPageById.has(id)) characterPageById.set(id, p);
  }

  function targets(p) {
    const out = new Set();
    for (const m of p.content.matchAll(LINK)) {
      const url = m[1].endsWith("/") ? m[1] : `${m[1]}/`;
      if (byUrl.has(url)) out.add(url);
    }
    if (p.kind === "seasons") {
      for (const pov of Array.isArray(p.data.povs) ? p.data.povs : []) {
        if (pov && pov.tier) continue; // a gated witness: tier-visible only above
        const c = characterPageById.get(String((pov && pov.id) || "").toLowerCase());
        if (c) out.add(c.url);
      }
    }
    return out;
  }

  const failures = [];
  for (const edition of allEditions()) {
    const filter = filterFor(edition);
    const carried = new Set(pages.filter((p) => isContentIncluded(p.data, filter)).map((p) => p.url));
    const bySource = {};
    const reported = [];
    for (const url of carried) {
      const source = byUrl.get(url);
      for (const target of targets(source)) {
        if (carried.has(target)) continue;
        if (isTierExcluded(byUrl.get(target).data, filter)) continue;
        if (source.kind === "seasons") {
          failures.push(`${edition.id}: chapter ${url} links ${target}, which this edition leaves out.`);
        } else {
          bySource[source.kind] = (bySource[source.kind] || 0) + 1;
          reported.push(`${url} -> ${target}`);
        }
      }
    }
    const total = reported.length;
    const detail = Object.keys(bySource).sort().map((k) => `${k} ${bySource[k]}`).join(", ");
    console.log(
      `check-edition-isolation: ${edition.id} (${edition.tier}) carries ${carried.size} of ${pages.length} pages; ` +
        `${total} link(s) from carried pages lead to pages it leaves out${total ? ` (from ${detail})` : ""}.`
    );
    if (list) for (const line of reported.sort()) console.log(`  ${line}`);
  }

  if (failures.length) {
    for (const f of failures) console.error(`FAIL  ${f}`);
    console.error(
      `check-edition-isolation: ${failures.length} chapter link(s) to left-out pages. A chapter's cast is carried by ` +
        "lib/content-filter.js; tag the target into the edition, or drop the link."
    );
    process.exit(1);
  }
}

main();
