// Shared CHARACTERS/TOPICS/THREADS content filtering (see .cpanel.yml for
// the full deploy.conf-driven explanation). Used by .eleventy.js for the
// existing whole-page inclusion checks, and by src/_data/scenePovPages.js
// for the finer-grained per-scene, per-character POV page inclusion.
const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");
const { threadForSeason, STORYLINE_THREADS } = require("./storyline-threads");
const { getEdition, tierVisible } = require("./editions");

function parseFilterList(envValue) {
  return String(envValue || "")
    .split(",")
    .map((s) => s.trim().toLowerCase())
    .filter(Boolean);
}

// REFERENCE PAGES ON THE UPPER TIERS (Dermot, 25 November 2026: "Yes, carry
// them all"). The tier ladder (lib/editions.js, 2026-09-03) says the tiers
// nest and the contemplative editions are the complete view. Threads made that
// true of chapters, but lore, glossary and codex pages were still picked by tag
// alone, so fellowshipoflight.org carried 64 of 201 lore pages and 60 of those
// linked to a page it left out (Kieme's Visible Hand -> the Cosmic Limitation
// on Evil, Kieme, the Levrils). A named reading edition at the general or
// contemplative tier now carries every lore, glossary and codex page its tier
// gate allows, as the canonical site does; its chapters, journal and newest
// lists still narrow by thread and tag. Character pages joined the same day
// ("Yes, characters too"): about 40 lore pages per edition still linked to a
// person the edition left out (Brother Daire, Asteria the Sage). A character's
// "View from" POV pages still need their chapter on the build
// (isCharacterPovIncluded), so the story itself narrows as before. Not a codex site (narrow on purpose,
// outside the ladder), not the default edition (unfiltered already, and the
// edition a fork's own TOPICS narrow), and not the children's or young-adult
// tiers, which stay chosen page by page for their reading level. Timeline
// entries joined the same day (the critic read of #2127 to #2131, ruled as
// recommended): five links on pages these editions carry still led to a
// timeline entry they left out. The Journal still narrows.
const REFERENCE_COMPLETE_TIERS = ["general", "contemplative"];

function editionCarriesAllReference(edition) {
  return Boolean(edition) &&
    edition.id !== "default" &&
    !edition.codexSite &&
    REFERENCE_COMPLETE_TIERS.includes(String(edition.tier || "").toLowerCase());
}

// The reference kinds the rule above covers, read from where a page lives.
const REFERENCE_DIR = /(^|\/)src\/(lore|glossary|codex|timeline)\//;

function isReferencePage(data) {
  const inputPath = String((data && data.page && data.page.inputPath) || "").replace(/\\/g, "/");
  return REFERENCE_DIR.test(inputPath);
}

function getContentFilter() {
  const characters = parseFilterList(process.env.CHARACTERS);
  const topics = parseFilterList(process.env.TOPICS);
  const threads = parseFilterList(process.env.THREADS);
  return {
    // See REFERENCE PAGES ON THE UPPER TIERS above.
    referenceComplete: editionCarriesAllReference(getEdition()),
    characters,
    threads,
    // Tags conventionally embed character slugs too (e.g. a timeline entry
    // tagged "aldera"), so CHARACTERS also participates in tag matching.
    // THREADS joins the same set so a lore/timeline/glossary/codex entry
    // explicitly tagged with a thread id (e.g. "founding-era") is pulled in
    // the same way a TOPICS match would be, on top of the season-membership
    // check isSeasonInIncludedThread does below for chapters specifically.
    tagMatches: new Set([...characters, ...topics, ...threads]),
    active: characters.length > 0 || topics.length > 0 || threads.length > 0,
    // The reading tier this build sits at - its edition's `tier`
    // (lib/editions.js; the default edition, and so every third-party fork,
    // is the general tier). Not a deploy.conf key and never will be: a tier
    // is a property of the edition, resolved by domain, and the whole point
    // of gating content by it (below) is that no per-clone value can open it.
    tier: getEdition().tier
  };
}

// THE TIER GATE (Dermot's ruling, 2026-09-04, replacing `private: true`).
//
// A thread that names a `tier` in lib/storyline-threads.js is visible only
// on a build whose edition sits at that tier or above - church-space, gated
// to the contemplative tier, is absent on the children's, young-adult and
// general tiers, which includes the unfiltered canonical site, GitHub Pages,
// local dev and every third-party fork, since all of those resolve the
// default edition at the general tier. It is the same predicate the
// tier-gated `::: pov` blocks use (lib/editions.js tierVisible), applied one
// level up: a whole thread instead of one block.
//
// What this replaced, and why it is the same outcome. Privacy was OPT-IN
// inclusion - a private thread was excluded everywhere unless a build named
// its id in CHARACTERS/TOPICS/THREADS - and it existed because church-space
// "belonged to one pair of domains". Since the tier ladder (2026-09-03) the
// truer statement is that it belongs to the contemplative TIER, and the
// contemplative editions already name it in their filters, so gating by tier
// gives every domain exactly the page set it had. What changed is the shape:
// the gate is a property of the build's edition rather than of what a
// deploy.conf chose to name, and once a build is past the gate a gated
// thread is ORDINARY content - included unless a filter narrows it out, the
// same rule as everything else in this file. There is no longer an
// "excluded unless named in" case anywhere.
//
// Applied REGARDLESS of filter.active and before the normal narrowing checks,
// because the gate has to hold on the unfiltered build too - that is the
// case that matters most.
function isThreadIncluded(threadId, filter) {
  const thread = STORYLINE_THREADS.find((t) => t.id === threadId);
  if (!thread || !thread.tier) return true;
  return tierVisible(thread.tier, filter.tier);
}

// The tier-gated storyline thread a page belongs to (via its own season, its
// tags/category, or an explicit `threadId` front-matter field - the same
// membership signals isTierExcluded checks), or null if it belongs to no
// gated thread. Filter-INDEPENDENT: it answers "which gated thread is
// this?", not "should this build hide it?" - so a page on a build that sits
// at the thread's tier still resolves here. Used by .eleventy.js to point an
// excluded page's placeholder at that thread's own homeDomain, which (unlike
// the default reference domain, a general-tier build) actually has the page.
function gatedThreadForPage(data) {
  return threadForPage(data, (thread) => Boolean(thread.tier));
}

// The registered storyline thread a page belongs to that satisfies `matches`
// - by season first (chapters), then by tag/category/threadId - or null.
// The one membership walk behind both per-thread properties a page can
// inherit: the tier gate (gatedThreadForPage) and the comments board
// (.eleventy.js's `giscusBoard`, matching on `giscusProfile`). A page's
// thread is decided by the same signals whichever property is being asked
// about, which is what keeps "gated to the contemplative tier" and "posts to
// the Communion's board" true of exactly the same set of pages.
function threadForPage(data, matches) {
  const pick = (threadId) => {
    const thread = STORYLINE_THREADS.find((t) => t.id === threadId);
    return thread && matches(thread) ? thread : null;
  };
  if (data.season !== undefined && data.season !== null) {
    const bySeason = pick(threadForSeason(data.season).id);
    if (bySeason) return bySeason;
  }
  const candidates = Array.isArray(data.tags) ? data.tags.map((t) => String(t).toLowerCase()) : [];
  if (data.category) candidates.push(String(data.category).toLowerCase());
  if (data.threadId) candidates.push(String(data.threadId).toLowerCase());
  for (const c of candidates) {
    const byTag = pick(c);
    if (byTag) return byTag;
  }
  return null;
}

// True if a page belongs to a tier-gated thread this build sits below - via
// its own season (chapters, through threadForSeason), its tags/category
// (characters, lore, glossary, codex, timeline - the same fields
// hasMatchingTag reads), or an explicit `threadId` front-matter field (a
// thread's own standalone landing page under src/threads/<id>/, and the
// Season 8 index pages). Checked regardless of filter.active, and before the
// normal narrowing checks below, since the gate must hold on the unfiltered
// full-site build too, not just on a narrowed one.
//
// One exception (Dermot, 28 December 2026, "Open Season 8"): a thread with
// `openSeasonsTier` shows its chapters and season pages on an unfiltered
// build at that tier, while its other pages stay behind the gate.
function isTierExcluded(data, filter) {
  const thread = gatedThreadForPage(data);
  if (!thread || tierVisible(thread.tier, filter.tier)) return false;
  return !(opensSeasons(thread, filter) && isSeasonPageOf(data, thread));
}

function opensSeasons(thread, filter) {
  return Boolean(thread.openSeasonsTier) && !filter.active && tierVisible(thread.openSeasonsTier, filter.tier);
}

// A chapter carries its season; a season or episode index page only its path.
function isSeasonPageOf(data, thread) {
  const inputPath = String((data.page && data.page.inputPath) || "");
  const m = /[\\/]seasons[\\/]s(\d+)[\\/]/.exec(inputPath);
  const season = data.season !== undefined && data.season !== null ? data.season : m && m[1];
  return season !== null && season !== undefined && (thread.seasons || []).includes(Number(season));
}

// Whether a thread is named in listings (/threads/, /seasons/, /start/): the
// thread is carried whole, or its seasons are open here.
function isThreadListed(thread, filter) {
  return isThreadIncluded(thread.id, filter) || opensSeasons(thread, filter);
}

function hasMatchingTag(data, filter) {
  if (!filter.tagMatches.size) return false;
  const tags = Array.isArray(data.tags) ? data.tags.map((t) => String(t).toLowerCase()) : [];
  const category = data.category ? String(data.category).toLowerCase() : null;
  return tags.some((t) => filter.tagMatches.has(t)) || (category !== null && filter.tagMatches.has(category));
}

function hasMatchingPov(data, filter) {
  if (!filter.characters.length) return false;
  const povs = Array.isArray(data.povs) ? data.povs : [];
  return povs.some((p) => filter.characters.includes(String((p && p.id) || "").toLowerCase()));
}

const CHARACTERS_DIR = path.join(__dirname, "..", "src", "characters");

function isCharacterIncluded(data, filter) {
  if (isTierExcluded(data, filter)) return false;
  if (!filter.active) return true;
  // REFERENCE PAGES ON THE UPPER TIERS, characters included (25 November
  // 2026). Not keyed on inputPath: the POV route passes the character's bare
  // front matter (characterDataById), and every caller here is a character.
  if (filter.referenceComplete) return true;
  if (filter.characters.includes(String(data.id || "").toLowerCase()) || hasMatchingTag(data, filter)) return true;
  // A CHAPTER CARRIES ITS CAST (Dermot, 7 December 2026, verbatim "if an
  // edition includes a chapter than mentions a character then it should also
  // include that character", and "make sure each edition is readable in
  // isolation"). Surfaced on starquest.site, which carried s04e00c01 by its
  // orbital-five-o tag and rendered its two other witnesses, Tissadelle
  // Shepherd and Zoe Smith, as placeholders.
  const cast = chapterCastFor(filter);
  const inputPath = String((data.page && data.page.inputPath) || "").replace(/\\/g, "/");
  const slug = inputPath ? path.basename(inputPath, ".md").toLowerCase() : "";
  return cast.has(String(data.id || "").toLowerCase()) || (slug !== "" && cast.has(slug));
}

// What "mentions" means for the rule above: a chapter mentions a character
// when the character is one of its witnesses (`povs:` or a `::: pov` block)
// or the chapter links the character's page - the same two signals
// scripts/extract-characters.js reads. A name in the prose with neither is not
// counted: the record has no reliable way to tell a name from a word. A
// `::: pov` block gated above this build's tier is dropped before rendering,
// so its witness, and any link inside it, does not count here either.
const SEASONS_DIR = path.join(__dirname, "..", "src", "seasons");
const POV_LINE = /^:{3}\s*pov\s+([a-z0-9-]+)(?:\s+tier=([a-z-]+))?\s*$/i;
const CHAR_LINK = /\/characters\/([a-z0-9-]+)\/?/gi;

let chapterCorpus = null;

// Every chapter's front matter and the witnesses and character links it
// shows at each tier, read once per process.
function readChapterCorpus() {
  if (chapterCorpus) return chapterCorpus;
  chapterCorpus = [];
  const walk = (dir) => {
    let entries = [];
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (entry.name.endsWith(".md") && entry.name !== "index.md" && entry.name !== "README.md") {
        const { data, content } = matter(fs.readFileSync(full, "utf8"));
        if (data.season === undefined || data.season === null) continue;
        // Each mention keeps the tier of the block it sits in (null = ungated).
        const mentions = [];
        const gatedWitnesses = new Set();
        let blockTier = null;
        for (const line of content.split(/\r?\n/)) {
          const pov = line.match(POV_LINE);
          if (pov) {
            blockTier = pov[2] ? pov[2].toLowerCase() : null;
            if (blockTier) gatedWitnesses.add(pov[1].toLowerCase());
            mentions.push({ id: pov[1].toLowerCase(), tier: blockTier });
            continue;
          }
          if (/^:{3}\s*$/.test(line)) {
            blockTier = null;
            continue;
          }
          for (const m of line.matchAll(CHAR_LINK)) mentions.push({ slug: m[1].toLowerCase(), tier: blockTier });
        }
        // A `povs:` entry counts unless its only blocks are tier-gated.
        const blockIds = new Set(mentions.filter((m) => m.id && !m.tier).map((m) => m.id));
        for (const p of Array.isArray(data.povs) ? data.povs : []) {
          const id = String((p && p.id) || "").toLowerCase();
          if (id && (blockIds.has(id) || !gatedWitnesses.has(id))) mentions.push({ id, tier: null });
        }
        chapterCorpus.push({ data, mentions });
      }
    }
  };
  walk(SEASONS_DIR);
  return chapterCorpus;
}

// The ids and page slugs of every character a chapter this build carries
// mentions (see above). Seeded only from chapters the filter carries on its
// own, so it is one hop and never a fixpoint: a carried character's page does
// not carry further characters. Cached on the filter object.
function chapterCastFor(filter) {
  if (filter.chapterCast instanceof Set) return filter.chapterCast;
  const cast = new Set();
  if (filter.active && Array.isArray(filter.characters)) {
    for (const { data, mentions } of readChapterCorpus()) {
      if (!isChapterIncluded(data, filter)) continue;
      for (const m of mentions) {
        if (m.tier && !tierVisible(m.tier, filter.tier)) continue;
        if (m.id) {
          cast.add(m.id);
          const page = characterFileById(m.id);
          if (page) cast.add(page);
        } else {
          cast.add(m.slug);
          const ch = characterDataBySlug(m.slug);
          if (ch && ch.id) cast.add(String(ch.id).toLowerCase());
        }
      }
    }
  }
  Object.defineProperty(filter, "chapterCast", { value: cast, enumerable: false, configurable: true, writable: true });
  return cast;
}

// A chapter's own season, not its tags, is what identifies which storyline
// thread it belongs to (see lib/storyline-threads.js) - a chapter never
// needs its own `thread` front matter field, since thread membership is
// season-level, the same way title/description are season-level rather
// than repeated per chapter.
function isSeasonInIncludedThread(data, filter) {
  if (!filter.threads.length) return false;
  return filter.threads.includes(threadForSeason(data.season).id);
}

function isChapterIncluded(data, filter) {
  if (isTierExcluded(data, filter)) return false;
  if (!filter.active) return true;
  return hasMatchingPov(data, filter) || hasMatchingTag(data, filter) || isSeasonInIncludedThread(data, filter);
}

function isTopicPageIncluded(data, filter) {
  if (isTierExcluded(data, filter)) return false;
  if (!filter.active) return true;
  // REFERENCE PAGES ON THE UPPER TIERS. Keyed on where the page lives, so a
  // caller that passes bare front matter (src/_data/latestLore.js, the
  // homepage's newest list) still narrows by tag, as it should.
  if (filter.referenceComplete && isReferencePage(data)) return true;
  return hasMatchingTag(data, filter);
}

// Per-character granularity for the individual scene/POV pages: unlike
// isChapterIncluded (any matching POV pulls in the whole chapter, tags
// included), a single character's own POV page is real content only when
// THAT CHARACTER is on this build - named in CHARACTERS, or (since
// 2026-09-02) carrying a tag the build's TOPICS/THREADS match on their own
// character page, which is the same test isCharacterIncluded applies to the
// page a "View from" button sits beside. A chapter's tags still cannot grant
// a POV page: they identify the chapter, not the witness. (One later case,
// a witness with no character page at all, is noted at the return below.)
//
// Until 2026-09-02 only CHARACTERS could grant one, on the reasoning that a
// topic does not identify a specific character. True of the chapter's tags;
// not true of the character's own. The consequence surfaced on
// undercover-pets.com, which narrows by TOPICS and THREADS and names no
// CHARACTERS: every one of its 57 "View from" pages rendered as a "Not
// included in this edition" placeholder, Barsik's included, on the domain
// whose reader profile is built around following one animal's viewpoint.
//
// `characterData` is the character's own front matter; when omitted it is
// looked up by id from src/characters/ (cached), so the scene-POV builder
// needs no extra plumbing and tests can pass a hand-built page.
function isCharacterPovIncluded(characterId, filter, chapterData, characterData) {
  if (chapterData && isTierExcluded(chapterData, filter)) return false;
  if (!filter.active) return true;
  const id = String(characterId || "").toLowerCase();
  if (filter.characters.includes(id)) return true;
  // On the tag route the chapter has to be on this build as well (since
  // 2026-09-13): a POV page is one witness's cut of a chapter, and a witness
  // carried by tag does not carry a chapter the build excludes with them.
  // Surfaced when Season 1 came off undercover-pets.com (Dermot's decision):
  // Aldera's page stays on that domain by tag, so without this her Season 1
  // viewpoints would have rendered there under chapters that had become
  // placeholders. CHARACTERS stays an outright grant above: a chapter that
  // carries a named character's POV is included by that POV anyway.
  if (chapterData && !isChapterIncluded(chapterData, filter)) return false;
  const data = characterData === undefined ? characterDataById(id) : characterData;
  // A witness with no character page (the bee of the third hive, Ferdia,
  // Orlagh Dunne) has no tags to be carried by. An edition that carries every
  // character page (referenceComplete, 25 November 2026) carries that witness
  // too (26 November 2026); every other narrowed build still shows the
  // placeholder. The chapter checks above run first whenever the chapter is
  // passed, as the scene-POV builder always passes it, so this grants nothing
  // under a chapter the build excludes.
  return data ? isCharacterIncluded(data, filter) : Boolean(filter.referenceComplete);
}

let characterDataCache = null;

// Front matter of every character page, keyed by its `id` (the value POV
// blocks and `povs:` use), falling back to the filename slug for a page
// with no id. Read once per process: the scene-POV builder asks for every
// POV of every chapter, and the corpus does not change under a build.
let characterSlugById = null;
let characterDataBySlugCache = null;

function loadCharacterData() {
  if (characterDataCache) return;
  characterDataCache = new Map();
  characterSlugById = new Map();
  characterDataBySlugCache = new Map();
  let files = [];
  try {
    files = fs.readdirSync(CHARACTERS_DIR).filter((f) => f.endsWith(".md") && f !== "index.md" && f !== "README.md");
  } catch {
    files = [];
  }
  for (const file of files) {
    const { data } = matter(fs.readFileSync(path.join(CHARACTERS_DIR, file), "utf8"));
    const slug = file.replace(/\.md$/, "").toLowerCase();
    const key = String(data.id || slug).toLowerCase();
    if (!characterDataCache.has(key)) {
      characterDataCache.set(key, data);
      characterSlugById.set(key, slug);
    }
    characterDataBySlugCache.set(slug, data);
  }
}

function characterDataById(id) {
  loadCharacterData();
  return characterDataCache.get(String(id || "").toLowerCase()) || null;
}

// The page slug (filename) of the character whose `id` this is, or null.
function characterFileById(id) {
  loadCharacterData();
  return characterSlugById.get(String(id || "").toLowerCase()) || null;
}

// A character's front matter by its page slug, the form a link uses.
function characterDataBySlug(slug) {
  loadCharacterData();
  return characterDataBySlugCache.get(String(slug || "").toLowerCase()) || null;
}

// Matches an in-repo link target like /star-rangers/lore/planets/aspenar/
// or /star-rangers/glossary/plural-minds/ anywhere in a character's raw
// markdown body - deliberately not anchored to `[text](...)` syntax alone,
// since a stray `href="..."` would carry the same meaning.
const RELATED_LINK_PATTERN = /\/star-rangers\/(lore|timeline|glossary)\/[a-z0-9-/]+/gi;

// A character's own bio is already the site's best record of which lore,
// timeline, and glossary entries matter for understanding them - every
// character page in this repo cross-links its relevant background rather
// than restating it. So when a CHARACTERS-filtered deploy narrows the site
// to a handful of characters, this walks each included character's raw
// markdown for exactly those links and returns the set of lore/timeline/
// glossary page URLs (site-relative, no /star-rangers prefix, matching
// Eleventy's own `item.url`) that deploy should carry along even though
// nothing tagged them for that character explicitly.
function getRelatedContentUrls(filter) {
  const urls = new Set();
  if (!filter.active || !filter.characters.length) return urls;

  let files;
  try {
    files = fs.readdirSync(CHARACTERS_DIR).filter((f) => f.endsWith(".md"));
  } catch {
    return urls;
  }

  for (const file of files) {
    const raw = fs.readFileSync(path.join(CHARACTERS_DIR, file), "utf8");
    const { data, content } = matter(raw);
    if (!isCharacterIncluded(data, filter)) continue;

    for (const match of content.matchAll(RELATED_LINK_PATTERN)) {
      urls.add(match[0].replace(/^\/star-rangers/, ""));
    }
  }

  return urls;
}

// Flags a page that carries one of a tier-gated thread's hand-curated
// `signatureTags` (lib/storyline-threads.js) without also carrying the
// thread's own id tag - the missing-tag failure mode `isTierExcluded` can't
// detect on its own, since it only gates what's already tagged. The stake
// is no longer a privacy leak but it is still a tier leak: a page written
// for the contemplative tier that forgets its thread tag ships on every
// general-tier domain. Returns [{ threadId, signatureTag }] problems, empty
// if none. Takes a page's already-parsed front matter data; the caller
// (validate-content.js) supplies the relativePath for reporting.
function checkGatedThreadSignatureTags(data) {
  const problems = [];
  const tags = Array.isArray(data.tags) ? data.tags.map((t) => String(t).toLowerCase()) : [];
  if (!tags.length) return problems;

  for (const thread of STORYLINE_THREADS) {
    if (!thread.tier || !Array.isArray(thread.signatureTags)) continue;
    if (tags.includes(thread.id)) continue; // already correctly tagged
    for (const signature of thread.signatureTags) {
      if (tags.includes(signature)) {
        problems.push({ threadId: thread.id, signatureTag: signature });
      }
    }
  }
  return problems;
}

// Whether this build carries any chapter of a storyline thread. A thread's
// landing page is built on every edition, but on a narrowed one it may list
// nothing; such a page links to the domain that carries the thread and is
// marked noindex (weekly unit review of starquest.site, 10 Dec 2026,
// Dermot's "All as recommended"; his 7 Dec ruling on links that go nowhere).
// Reads the same corpus and the same isChapterIncluded the chapters
// collection uses, so the two cannot disagree.
function threadHasCarriedChapters(threadId, filter) {
  for (const { data } of readChapterCorpus()) {
    if (data.season === undefined) continue;
    if (threadForSeason(data.season).id !== threadId) continue;
    if (isChapterIncluded(data, filter)) return true;
  }
  return false;
}

// The same question for one season, or one episode of it (weekly unit review of
// young.fianilchruinne.com, 17 Dec 2026, Dermot's "Sounds good" on the
// recommended option). Returns "carried", "elsewhere" (the record has chapters
// here and this build leaves them all out) or "none" (no chapter is written
// yet, on any edition - those pages have nowhere to send a reader).
function seasonChaptersStatus(season, episode, filter) {
  let found = false;
  for (const { data } of readChapterCorpus()) {
    if (Number(data.season) !== Number(season)) continue;
    if (episode !== undefined && Number(data.episode) !== Number(episode)) continue;
    if (isChapterIncluded(data, filter)) return "carried";
    found = true;
  }
  return found ? "elsewhere" : "none";
}

module.exports = {
  editionCarriesAllReference,
  seasonChaptersStatus,
  isThreadListed,
  threadHasCarriedChapters,
  isReferencePage,
  parseFilterList,
  getContentFilter,
  hasMatchingTag,
  hasMatchingPov,
  isSeasonInIncludedThread,
  isThreadIncluded,
  threadForPage,
  gatedThreadForPage,
  isTierExcluded,
  isCharacterIncluded,
  isChapterIncluded,
  isTopicPageIncluded,
  isCharacterPovIncluded,
  characterDataById,
  chapterCastFor,
  checkGatedThreadSignatureTags,
  getRelatedContentUrls
};
