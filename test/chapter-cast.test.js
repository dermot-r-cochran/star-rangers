// A CHAPTER CARRIES ITS CAST (lib/content-filter.js; Dermot, 7 December 2026,
// verbatim "if an edition includes a chapter than mentions a character then
// it should also include that character", and "make sure each edition is
// readable in isolation"). For every edition, every character a carried
// chapter names as a witness or links must be carried too. The mentions are
// read here by their own simple walk, not by the module's parser, so the two
// have to agree.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");

const { EDITIONS, editionFor } = require("../lib/editions");

const SRC = path.join(__dirname, "..", "src");
const VARS = ["CHARACTERS", "TOPICS", "THREADS", "EDITION"];

function filesUnder(dir) {
  const out = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...filesUnder(full));
    else if (entry.name.endsWith(".md") && entry.name !== "index.md" && entry.name !== "README.md") out.push(full);
  }
  return out;
}

function page(full) {
  const { data, content } = matter(fs.readFileSync(full, "utf8"));
  const rel = path.relative(SRC, full).replace(/\\/g, "/");
  return { data: { ...data, page: { inputPath: `./src/${rel}`, url: `/${rel.replace(/\.md$/, "/")}` } }, content };
}

const chapters = filesUnder(path.join(SRC, "seasons")).map(page).filter((p) => p.data.season !== undefined);
const characters = filesUnder(path.join(SRC, "characters")).map(page);
const bySlug = new Map(characters.map((c) => [path.basename(c.data.page.inputPath, ".md"), c]));
const byId = new Map(characters.map((c) => [String(c.data.id || path.basename(c.data.page.inputPath, ".md")), c]));

// The character pages a chapter mentions: its witnesses and character
// links, leaving out what sits in a tier-gated block unless includeGated.
function mentioned(chapter, includeGated = false) {
  const out = new Set();
  const gated = new Set();
  const ungated = new Set();
  let inGated = false;
  for (const line of chapter.content.split(/\r?\n/)) {
    const pov = line.match(/^:::\s*pov\s+(\S+)(\s+tier=\S+)?\s*$/);
    if (pov) {
      inGated = Boolean(pov[2]);
      (inGated ? gated : ungated).add(pov[1]);
      continue;
    }
    if (/^:::\s*$/.test(line)) inGated = false;
    if (inGated && !includeGated) continue;
    for (const m of line.matchAll(/\/characters\/([a-z0-9-]+)/g)) if (bySlug.has(m[1])) out.add(bySlug.get(m[1]));
  }
  for (const p of chapter.data.povs || []) {
    if (!includeGated && gated.has(p.id) && !ungated.has(p.id)) continue;
    if (byId.has(p.id)) out.add(byId.get(p.id));
  }
  for (const id of includeGated ? [...ungated, ...gated] : ungated) if (byId.has(id)) out.add(byId.get(id));
  return out;
}

function withEdition(id, fn) {
  const saved = VARS.map((k) => [k, process.env[k]]);
  try {
    const ed = editionFor(id);
    process.env.EDITION = id;
    process.env.CHARACTERS = (ed.characters || []).join(",");
    process.env.TOPICS = (ed.topics || []).join(",");
    process.env.THREADS = (ed.threads || []).join(",");
    for (const k of Object.keys(require.cache)) if (k.includes(`${path.sep}lib${path.sep}`)) delete require.cache[k];
    const { getContentFilter, isTierExcluded } = require("../lib/content-filter");
    const { isContentIncluded } = require("../lib/classify-content");
    const filter = getContentFilter();
    filter.relatedUrls = new Set();
    return fn(filter, isContentIncluded, isTierExcluded);
  } finally {
    for (const [k, v] of saved) {
      if (v === undefined) delete process.env[k];
      else process.env[k] = v;
    }
    for (const k of Object.keys(require.cache)) if (k.includes(`${path.sep}lib${path.sep}`)) delete require.cache[k];
  }
}

for (const ed of EDITIONS) {
  test(`${ed.id}: every character a carried chapter mentions is carried`, () => {
    withEdition(ed.id, (filter, isContentIncluded, isTierExcluded) => {
      const missing = [];
      for (const chapter of chapters) {
        if (!isContentIncluded(chapter.data, filter)) continue;
        const contemplative = String(filter.tier) === "contemplative";
        for (const c of mentioned(chapter, contemplative)) {
          if (isTierExcluded(c.data, filter)) continue;
          if (!isContentIncluded(c.data, filter)) missing.push(`${chapter.data.page.url} -> ${c.data.page.url}`);
        }
      }
      assert.deepEqual(missing, []);
    });
  });
}

test("starquest carries the cast of s04e00c01", () => {
  withEdition("starquest", (filter, isContentIncluded) => {
    for (const slug of ["tissadelle-shepherd", "zoe-smith", "kai-larsen"]) {
      const c = bySlug.get(slug);
      assert.ok(c, slug);
      assert.ok(isContentIncluded(c.data, filter), slug);
    }
  });
});

test("the cast rule is one hop: a carried character does not carry another", () => {
  withEdition("pets", (filter, isContentIncluded) => {
    const carriedChapters = chapters.filter((ch) => isContentIncluded(ch.data, filter));
    const fromChapters = new Set();
    for (const ch of carriedChapters) for (const c of mentioned(ch)) fromChapters.add(c);
    const extra = characters.filter(
      (c) => isContentIncluded(c.data, filter) && !fromChapters.has(c) && !filter.referenceComplete
    );
    // Every extra is carried by its own tag or name, never by a link from
    // another character's page.
    const { hasMatchingTag } = require("../lib/content-filter");
    for (const c of extra) {
      assert.ok(
        filter.characters.includes(String(c.data.id || "").toLowerCase()) || hasMatchingTag(c.data, filter),
        c.data.page.url
      );
    }
  });
});
