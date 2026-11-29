"use strict";

// lib/lore-chapters.js — which chapters show a given lore page.
//
// The lore layout's "In the chapters" block (src/_includes/lore-entry.njk,
// since 2026-11-29, Dermot's direction: *"Lore pages should have links to
// chapters that explain, illustrate or reveal that lore, if any"*). It is the
// inverse of the two chapter-side blocks, so a reader standing on the Archive
// can reach the prose that shows it, and nothing here is authored: a chapter
// is listed for one of the same reasons the chapter side already uses, read
// the other way round.
//
//   revealed  the lore page's `revealed_by` names the chapter
//   revised   the lore page's `revised_by` names the chapter
//   named     the chapter's own `related:` names the page by exact title
//             (the anchor "From the Archive" uses, lib/archive-companions.js)
//   links     the chapter's source links to the page
//   cited     the page's source links to the chapter, by its season URL or
//             its permanent /c/<comment_id>/ alias (the anchor "In the
//             Archive" uses, lib/archive-backlinks.js)
//
// One relation per chapter, the first in that order. Chapters come from the
// build's own `chapters` collection, so a chapter a narrowed edition or a
// tier gate excludes never appears, and the list keeps story order.
//
// Matching is on prefix-free paths in the source, for the reason
// lib/archive-backlinks.js gives: SITE_PATH_PREFIX rewrites output, not source.

const { chapterLinkTargets, citesChapter } = require("./archive-backlinks");

const RELATION_ORDER = ["revealed", "revised", "named", "links", "cited"];

function namesChapter(value, chapterId) {
  if (!chapterId) return false;
  if (typeof value === "string") return value === chapterId;
  if (Array.isArray(value)) return value.includes(chapterId);
  return false;
}

// A chapter's source links to the page when it carries the page's path as a
// link target: after the site prefix, or opening a Markdown or HTML link.
function linksToPage(raw, pageUrl) {
  if (typeof raw !== "string" || typeof pageUrl !== "string" || !pageUrl.startsWith("/")) return false;
  return raw.includes(`/star-rangers${pageUrl}`) || raw.includes(`](${pageUrl}`) || raw.includes(`"${pageUrl}`);
}

// page: { title, url, raw, revealedBy, revisedBy }  (url prefix-free)
// chapters: [{ id, comment_id, title, url, season, episode, chapter, related, raw }],
//   already filtered and in story order
// returns: [{ id, title, url, relation }] in the order given.
function findLoreChapters(page, chapters) {
  if (!page) return [];
  const out = [];
  for (const ch of chapters || []) {
    if (!ch || typeof ch.id !== "string" || typeof ch.url !== "string") continue;
    let relation = null;
    if (namesChapter(page.revealedBy, ch.id)) relation = "revealed";
    else if (namesChapter(page.revisedBy, ch.id)) relation = "revised";
    else if (typeof page.title === "string" && Array.isArray(ch.related) && ch.related.includes(page.title)) relation = "named";
    else if (linksToPage(ch.raw, page.url)) relation = "links";
    else if (citesChapter(page.raw, chapterLinkTargets(ch))) relation = "cited";
    if (!relation) continue;
    out.push({ id: ch.id, title: typeof ch.title === "string" ? ch.title : ch.id, url: ch.url, relation });
  }
  return out;
}

module.exports = { RELATION_ORDER, linksToPage, findLoreChapters };
