"use strict";

// lib/archive-companions.js — which Archive entries accompany a chapter.
//
// The chapter layout's "From the Archive" aside (src/_includes/chapter.njk,
// since 2026-10-05) is the Archive accompanying the narrative: the entries
// for the terms a chapter meets, each shown with the entry's own one-line
// account, in the Archive's voice, where the reader is reading. Dermot's
// direction (story-bible/intake-2026-10-05.md, last section): the Archive as
// the in-story equivalent of the Book in the Hitchhiker's Guide television
// series, "in which the glossary accompanies the narrative" — the device,
// not the register.
//
// An entry accompanies a chapter for exactly two reasons, and both are
// authored, because the measurement that preceded this module found the
// prose and the Archive do not share vocabulary at the headword level (9
// glossary titles named across 16 of 94 chapters, by the case-sensitive rule
// lib/glossary-crosslinks.js runs on): a Book derived by headword would fire
// on fewer than one entry a chapter.
//
//   1. The page's `revealed_by` names the chapter: a page the chapter first
//      establishes belongs beside it by definition. Derived from the field
//      the 2026-09-20 revelation ruling added, so nothing is re-declared.
//   2. The chapter's own `related:` list names the page by title, resolved
//      the way every other `related:` list is (lib/related-terms.js): exact
//      title, glossary before lore, against the collections THIS BUILD
//      carries, so an entry a narrowed edition excludes drops out instead of
//      pointing at a placeholder. scripts/check-related-terms.js catches a
//      stale title on the full build.
//
// The text shown is the entry's own: a glossary entry's `short`, which
// stands alone by the 2026-10-02 rule; a lore or codex page's
// `description`. On a children's-tier build the `plain:` line takes its
// place where one exists, as it does on the glossary index.
//
// A lore page sits with its glossary entry (2026-12-15, Dermot: *"Some of
// the related lore for this chapter should be grouped with the relevant
// glossary entries"*, on S01E01C01, where Krenyi the term and Krenyi the
// lore page were listed apart). Derived, never authored: a lore page shown
// in the aside joins a glossary entry shown there when their slugs share a
// stem: the same slug, the same slug but for a plural s, or the lore slug
// extending the glossary slug with a hyphen (krenyi / krenyi,
// boundary-zone / boundary-zones).
//
// Links do not count, in either direction. Lore pages link glossary terms
// at every first mention, and glossary entries link whichever lore pages
// they mention, so a link-based rule paired The Told with Fliade on 44
// chapters. Ties go to glossary title order, so each lore page joins at
// most one entry. The list stays flat and in the same order otherwise, with
// each joined lore page moved to just after its entry and marked
// `groupedUnder` (the entry's URL).

const SECTION_ORDER = ["glossary", "lore", "codex"];
const SECTION_LABELS = { glossary: "Glossary", lore: "Lore", codex: "Codex" };

function slugOf(url) {
  const parts = String(url || "").split("/").filter(Boolean);
  return parts.length ? parts[parts.length - 1] : "";
}

const singular = (slug) => slug.replace(/s$/, "");

function sharesStem(glossarySlug, loreSlug) {
  if (!glossarySlug || !loreSlug) return false;
  if (singular(glossarySlug) === singular(loreSlug)) return true;
  return loreSlug.startsWith(`${glossarySlug}-`);
}

// entries: the companions, already in section then title order.
function groupLoreWithGlossary(entries) {
  const glossary = entries.filter((e) => e.section === "glossary");
  const under = new Map(); // glossary url -> [lore entries]
  const placed = new Set();
  for (const lore of entries.filter((e) => e.section === "lore")) {
    const host = glossary.find((g) => sharesStem(slugOf(g.url), slugOf(lore.url)));
    if (!host) continue;
    lore.groupedUnder = host.url;
    if (!under.has(host.url)) under.set(host.url, []);
    under.get(host.url).push(lore);
    placed.add(lore.url);
  }
  const out = [];
  for (const entry of entries) {
    if (placed.has(entry.url)) continue;
    out.push(entry);
    if (under.has(entry.url)) out.push(...under.get(entry.url));
  }
  return out;
}

function namesChapter(value, chapterId) {
  if (!chapterId) return false;
  if (typeof value === "string") return value === chapterId;
  if (Array.isArray(value)) return value.includes(chapterId);
  return false;
}

// The one-line account an entry shows beside the chapter.
function companionText(page, tier) {
  const plain = typeof page.plain === "string" ? page.plain.trim() : "";
  const plainChildren = typeof page.plainChildren === "string" ? page.plainChildren.trim() : "";
  if (tier === "children" && plainChildren) return plainChildren;
  if (tier === "children" && plain) return plain;
  const own = typeof page.short === "string" && page.short.trim()
    ? page.short.trim()
    : (typeof page.description === "string" ? page.description.trim() : "");
  return own || plain;
}

// pages: [{ title, url, section, category, short, description, plain, revealedBy }]
// related: the chapter's `related:` front matter (titles), or undefined
// returns: [{ title, url, section, label, category, text, relation, groupedUnder? }],
// relation one of "revealed" | "named", deduplicated by url, in section
// order then title order so the aside reads the same on every build.
function findArchiveCompanions(chapterData, related, pages, options) {
  const tier = options && options.tier;
  const chapterId = chapterData && typeof chapterData.id === "string" ? chapterData.id : null;
  const usable = (pages || []).filter((p) =>
    p && SECTION_ORDER.includes(p.section) && typeof p.title === "string" && typeof p.url === "string");

  const byUrl = new Map();
  const add = (page, relation) => {
    if (byUrl.has(page.url)) return;
    // Matched by `title` above; shown by the children's title where the
    // page carries one on a children's-tier build (2026-12-07).
    const shown = tier === "children" && typeof page.titleChildren === "string" && page.titleChildren.trim()
      ? page.titleChildren.trim() : page.title;
    byUrl.set(page.url, {
      title: shown,
      url: page.url,
      section: page.section,
      label: SECTION_LABELS[page.section],
      category: typeof page.category === "string" ? page.category : "",
      text: companionText(page, tier),
      relation,
    });
  };

  for (const page of usable) {
    if (namesChapter(page.revealedBy, chapterId)) add(page, "revealed");
  }

  // A `related:` title resolves glossary-first, then lore, then codex, the
  // same precedence lib/related-terms.js uses for the two it knows.
  for (const term of Array.isArray(related) ? related : []) {
    if (typeof term !== "string" || !term) continue;
    const match = SECTION_ORDER
      .map((section) => usable.find((p) => p.section === section && p.title === term))
      .find(Boolean);
    if (match) add(match, "named");
  }

  const sorted = Array.from(byUrl.values()).sort((a, b) =>
    SECTION_ORDER.indexOf(a.section) - SECTION_ORDER.indexOf(b.section) ||
    a.title.localeCompare(b.title, "en", { sensitivity: "base" })
  );
  return groupLoreWithGlossary(sorted);
}

module.exports = { SECTION_ORDER, SECTION_LABELS, companionText, findArchiveCompanions, sharesStem };
