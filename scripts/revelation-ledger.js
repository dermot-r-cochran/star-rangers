#!/usr/bin/env node
// The revelation ledger: which Archive pages the prose has revealed, and
// which it has not yet.
//
// Why this exists (Dermot's ruling, 2026-09-20 — `story-bible/intake-2026-09-20.md`):
// the Archive (lore, glossary, codex) stays fully open; it knows only what
// the record's own institutions could know at the record's present; and
// progressive revelation is tracked as revision, not as hidden pages.
// "Eventually all lore will be revealed by the prose." So every Archive
// page may declare `revealed_by` — the chapter id (s<NN>e<NN>c<NN>) whose
// prose first establishes its subject for the reader — and `revised_by`,
// the chapter ids after which the entry was revised because the record
// learned more. The pages with no `revealed_by` are the prose's worklist.
//
// Like list-canon-facts.js, this is derived from the corpus on every run
// rather than maintained as a document, because status documents in this
// repository have a recorded habit of going stale. Beside the declared
// chapter it prints the first chapter whose body names the page (the rule
// is lib/first-naming.js: capitalised or linked, body only, comments
// blanked), so a declaration can be checked against the prose and a page
// can be found that the prose already names without declaring it.
//
// Since issue #2738 the check also WARNS when a page's declared chapter
// comes after a chapter that already names it ("first revealed here" lags
// the prose). A warning is not a failure: the matcher cannot tell a passing
// mention from one that establishes the subject, and that call is the
// author's. Settle a warning by moving `revealed_by` or, where the earlier
// naming is passing and the declared chapter stands, by adding the page to
// ACCEPTED below with the earlier chapter and the reason. An accepted page
// warns again if a still earlier naming appears.
//
// Usage:
//   node scripts/revelation-ledger.js            # the ledger, story order
//   node scripts/revelation-ledger.js --check    # the gate (every declared
//                                                # id names a real chapter)
//                                                # plus the lag warnings
//   node scripts/revelation-ledger.js --unrevealed
//                                                # only the worklist
//
// Exit 1 only when a declared chapter id does not exist or a file fails to
// parse; the lag warnings and everything else are information, never a gate.

const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");
const { prepareBody, findNaming } = require("../lib/first-naming");

// Pages whose prose names the subject before the declared chapter, where the
// earlier naming was checked and the declared chapter kept. Keyed by the
// page's path under src/; `before` is the earlier chapter accepted, so a
// still earlier naming warns again.
const ACCEPTED = {
  "lore/counterpane-archecluster.md": {
    before: "s03e02c02",
    why: "S03E02C02 names it in passing (the order posting Shepherd to the seventh Counterpane revisit). The 5 Oct 2026 ruling (story-bible/intake-2026-10-05.md, point 5) keeps revealed_by on the Honest Clocks chapter, renumbered C02 to C03 on 18 Oct (822863af). S01E00C05 is about Counterpane, but its body never names it.",
  },
  // Accepted 13 Dec 2026 (#2738): each earlier naming is a passing one, on a
  // form, a manifest or in a list, and the declared chapter is where the
  // prose first treats the subject.
  "glossary/concordant.md": {
    before: "s01e00c05",
    why: "S01E00C05 quotes the record's qualifiers (\"Within any given Concordant.\"); S01E01C02 names and links it.",
  },
  "lore/planets/tir-na-nog.md": {
    before: "s01e00c06",
    why: "S01E00C06 names it on a registration line (\"Shepherd, Tissadelle. Tír na nÓg. Arrived 2824.\"); S02E02C01 is set there.",
  },
  "glossary/etheric.md": {
    before: "s01e00c11",
    why: "S01E00C11 names an instrument channel (\"the Etheric line, which was hers\"); S01E02C02 explains the layer.",
  },
  "lore/planets/pelagos-minor.md": {
    before: "s01e03c03",
    why: "S01E03C03 names it as a manifest destination (\"Destination: Pelagos Minor.\"); S01E03C04 arrives there.",
  },
  "glossary/smart-pet.md": {
    before: "s02e03c03",
    why: "S02E03C03:80 uses it as a grade (\"of about a Smart Pet's grade\"); S02E05C01 is the first chapter to link and explain it (#2801).",
  },
};

const ROOT = path.join(__dirname, "..");
const SEASONS_DIR = path.join(ROOT, "src", "seasons");
const ARCHIVE = [
  { label: "Lore", dir: path.join(ROOT, "src", "lore") },
  { label: "Glossary", dir: path.join(ROOT, "src", "glossary") },
  { label: "Codex", dir: path.join(ROOT, "src", "codex") },
];

const args = new Set(process.argv.slice(2));
const checkOnly = args.has("--check");
const unrevealedOnly = args.has("--unrevealed");

function walk(dir) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walk(full));
    else if (entry.isFile() && entry.name.endsWith(".md") && entry.name !== "README.md" && entry.name !== "index.md") out.push(full);
  }
  return out;
}

let failures = 0;
const rel = (f) => path.relative(ROOT, f).replace(/\\/g, "/");

// chapters, in story order, with their bodies for the mention scan
const chapters = [];
for (const file of walk(SEASONS_DIR)) {
  let parsed;
  try { parsed = matter(fs.readFileSync(file, "utf8")); }
  catch (err) { console.error(`PARSE ERROR: ${rel(file)}: ${err.message}`); failures++; continue; }
  const d = parsed.data;
  if (typeof d.season !== "number" || typeof d.chapter !== "number") continue;
  chapters.push({
    id: d.id || path.basename(file, ".md"), title: d.title || "(untitled)",
    season: d.season, episode: d.episode || 0, chapter: d.chapter,
    file: rel(file), body: prepareBody(parsed.content),
    // lines before the body's first line
    offset: String(parsed.orig).split(/\r?\n/).length - parsed.content.split(/\r?\n/).length,
  });
}
chapters.sort((a, b) => a.season - b.season || a.episode - b.episode || a.chapter - b.chapter);
const order = new Map(chapters.map((c, i) => [c.id, i]));

// The first chapter, in story order, whose body names the page.
function firstNaming(page) {
  for (const c of chapters) {
    const hit = findNaming(c.body, { title: page.title, section: page.sectionPath, slug: page.slug });
    if (hit) return { id: c.id, file: c.file, line: c.offset + hit.line, kind: hit.kind, text: hit.text, at: hit.at };
  }
  return null;
}
const firstMention = (page) => { const m = firstNaming(page); return m && m.id; };

const pages = [];
for (const section of ARCHIVE) {
  for (const file of walk(section.dir)) {
    let d;
    try { d = matter(fs.readFileSync(file, "utf8")).data; }
    catch (err) { console.error(`PARSE ERROR: ${rel(file)}: ${err.message}`); failures++; continue; }
    const revealed = d.revealed_by == null ? null : String(d.revealed_by);
    const revised = Array.isArray(d.revised_by) ? d.revised_by.map(String) : d.revised_by == null ? [] : [String(d.revised_by)];
    for (const id of [revealed, ...revised].filter(Boolean)) {
      if (!order.has(id)) { console.error(`${rel(file)}: ${revealed === id ? "revealed_by" : "revised_by"} names ${id}, which is not a published chapter`); failures++; }
    }
    pages.push({
      section: section.label, file: rel(file), title: d.title || path.basename(file, ".md"), revealed, revised,
      key: path.relative(path.join(ROOT, "src"), file).replace(/\\/g, "/"),
      slug: path.basename(file, ".md"), sectionPath: section.label.toLowerCase(),
    });
  }
}

if (checkOnly) {
  const lagging = [];
  let accepted = 0;
  for (const p of pages) {
    if (!p.revealed || !order.has(p.revealed)) continue;
    const m = firstNaming(p);
    if (!m || order.get(m.id) >= order.get(p.revealed)) continue;
    const ok = ACCEPTED[p.key];
    if (ok && order.has(ok.before) && order.get(m.id) >= order.get(ok.before)) { accepted++; continue; }
    lagging.push({ p, m });
  }
  lagging.sort((a, b) => order.get(a.m.id) - order.get(b.m.id) || a.p.file.localeCompare(b.p.file));
  for (const { p, m } of lagging) {
    const from = Math.max(0, (m.at || 0) - 50);
    const snip = m.text.slice(from, from + 130).trim();
    console.warn(`warning: ${p.file}: revealed_by ${p.revealed}, but ${m.kind === "link" ? "linked" : "named"} earlier at ${m.file}:${m.line}: "${snip}"`);
  }
  if (lagging.length || accepted) console.log(`revelation ledger: ${lagging.length} page(s) named in the prose before their declared chapter (warning only, issue #2738)${accepted ? `; ${accepted} accepted` : ""}.`);
  console.log(failures ? `revelation ledger: ${failures} problem(s)` : `revelation ledger: every declared chapter exists (${pages.filter((p) => p.revealed).length} of ${pages.length} Archive pages revealed).`);
  process.exit(failures ? 1 : 0);
}

const revealedPages = pages.filter((p) => p.revealed && order.has(p.revealed)).sort((a, b) => order.get(a.revealed) - order.get(b.revealed) || a.title.localeCompare(b.title));
const unrevealed = pages.filter((p) => !p.revealed);

if (!unrevealedOnly) {
  console.log("REVEALED — in story order (declared chapter · first chapter that names the title)");
  let current = null;
  for (const p of revealedPages) {
    if (p.revealed !== current) { current = p.revealed; const c = chapters[order.get(current)]; console.log(`\n${c.id} — ${c.title}`); }
    const m = firstMention(p);
    const note = m && order.get(m) < order.get(p.revealed) ? ` · named earlier in ${m}` : m && m !== p.revealed ? ` · first named in ${m}` : m ? "" : " · never named in prose";
    console.log(`  - ${p.section}: ${p.title}${p.revised.length ? ` · revised after ${p.revised.join(", ")}` : ""}${note}`);
  }
}

console.log(`\nUNREVEALED — the prose's worklist (${unrevealed.length} pages; · first chapter that names the title, if any)`);
for (const section of ARCHIVE) {
  const list = unrevealed.filter((p) => p.section === section.label).sort((a, b) => a.title.localeCompare(b.title));
  if (!list.length) continue;
  console.log(`\n${section.label} (${list.length})`);
  for (const p of list) { const m = firstMention(p); console.log(`  - ${p.title}${m ? ` · named in ${m}` : ""}`); }
}

console.log(`\nArchive pages: ${pages.length}; revealed ${revealedPages.length}, unrevealed ${unrevealed.length}; chapters ${chapters.length}.`);
process.exit(failures ? 1 : 0);
