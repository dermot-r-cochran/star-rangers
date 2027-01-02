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
// naming is passing and the declared chapter stands, by adding that chapter
// to the page's entry in ACCEPTED below, with the reason. Acceptance is per
// chapter: any other chapter before the declared one that names the page
// still warns.
//
// It also WARNS when the declared chapter's body never mentions the page at
// all (the Record Leaf case, #2738). Here a lowercase multi-word name counts
// ("record leaf"), since the question is only whether the chapter speaks of
// it. Each warning says whether a later chapter names the page, or none
// does; the second is often a descriptive title ("Rank, Insignia, and the
// Ranger Uniform") whose chapter establishes the subject without using it.
// Settle one by moving `revealed_by`, or by an entry in NOT_NAMED_ACCEPTED.
//
// --archive-text lists, for information only, where an Archive page's own
// text names another page whose `revealed_by` comes later than the first
// chapter the first page is listed under ("In the Archive": its own
// revealed_by or revised_by, or a chapter it cites). By the 2026-09-20
// ruling the Archive is an additional point of view, not a spoiler, and
// `revealed_by` is defined by the prose alone, so nothing it lists is a
// fault or a reason to move a value. It is not part of --check.
//
// Usage:
//   node scripts/revelation-ledger.js            # the ledger, story order
//   node scripts/revelation-ledger.js --check    # the gate (every declared
//                                                # id names a real chapter)
//                                                # plus the two warnings
//   node scripts/revelation-ledger.js --unrevealed
//                                                # only the worklist
//   node scripts/revelation-ledger.js --archive-text
//                                                # Archive text naming
//                                                # later-revealed pages
//
// Exit 1 only when a declared chapter id does not exist or a file fails to
// parse; the lag warnings and everything else are information, never a gate.

const fs = require("fs");
const path = require("path");
const matter = require("gray-matter");
const { prepareBody, findNaming, firstLag } = require("../lib/first-naming");
const { chapterLinkTargets } = require("../lib/archive-backlinks");

// Chapters that name a page before its declared chapter, each read and judged
// a passing naming that does not establish the subject (13 Dec 2026, #2738).
// Keyed by the page's path under src/; `chapters` lists the accepted ids.
const ACCEPTED = {
  "lore/counterpane-archecluster.md": {
    chapters: ["s03e02c02"],
    why: "S03E02C02 names it in passing (the order posting Shepherd to the seventh Counterpane revisit). The 5 Oct 2026 ruling (story-bible/intake-2026-10-05.md, point 5) keeps revealed_by on the Honest Clocks chapter, renumbered C02 to C03 on 18 Oct (822863af). S01E00C05 is about Counterpane, but its body never names it.",
  },
  "glossary/concordant.md": {
    chapters: ["s01e00c05"],
    why: "S01E00C05 quotes the record's qualifier (\"Within any given Concordant.\"); S01E00C07 is the first to name and link it.",
  },
  "glossary/etheric.md": {
    chapters: ["s01e00c11"],
    why: "S01E00C11 names an instrument channel (\"the Etheric line, which was hers\").",
  },
  "lore/planets/pelagos-minor.md": {
    chapters: ["s01e03c03"],
    why: "S01E03C03 names it as a manifest destination (\"Destination: Pelagos Minor.\"); S01E03C04 is set there.",
  },
  "glossary/smart-pet.md": {
    chapters: ["s02e03c03"],
    why: "S02E03C03:80 uses it as a grade (\"of about a Smart Pet's grade\"); S02E05C01 is the first chapter to link it (#2801).",
  },
};

// Pages whose declared chapter never mentions them by name, where the
// chapter was read and judged to establish the subject all the same.
const NOT_NAMED_ACCEPTED = {
  "lore/counterpane-archecluster.md": "S03E02C03 (Honest Clocks) is set on the surveyed membrane of Counterpane and names it only in its front matter; the 5 Oct 2026 ruling (story-bible/intake-2026-10-05.md, point 5) keeps revealed_by on that chapter.",
  "glossary/hearting.md": "S20E01C01 uses the word twice in lower case, as the common noun it is, which the check for a capitalised or linked name does not see.",
  "lore/teach-na-faire.md": "S18E01C01 (The Night's Line) is set at the house and establishes it, and names it only in its front matter (its location line and first canon_facts line); the Season 18 intakes record the page as owed by revealed_by s18e01c01 (story-bible/intake-2026-12-08-s18e01.md, Owed after this lands).",
  "lore/gudrid.md": "S19E01C01 names the hull three times in its prose, each time in italics as a ship's name (*Gudrid*), and the check passes over a one-word name that follows an asterisk, as it does one that opens a sentence.",
  "lore/survey-corps-standards-office.md": "S01E00C05 (Survives Correction) sets its second scene on the Office's calibration floor and establishes it; its prose says only *the Standards Office*, and the full name is in its location line (story-bible/intake-2026-12-27-survey-standards-office.md, Chosen, not ruled).",
  "lore/tideward-sisterhood.md": "S13E02C01 (The Same Hand) is set in the order's scriptorium and establishes it; its prose says only *the Sisterhood* and *the Abbey*, and the full name is in its location line and its viewpoint labels (story-bible/intake-2026-12-29-tideward-sisterhood.md, Chosen, not ruled).",
  "lore/compact-administration.md": "S04E00C01 (What It Did Not Say) sets its second scene at Compact Administration and is the first chapter headed with that name; its prose never says the name, which is in its location line, and the first chapter whose prose says it is S10E07C01 (story-bible/intake-2026-12-29-compact-administration.md, Chosen, not ruled).",
  "lore/eden-detective-bureau.md": "S02E01C01 (The Desk That Called First) opens at the bureau's side door and establishes it; its prose says only *the bureau*, and the name is in its location line, *Eden Space Habitat, Detective Bureau* (story-bible/intake-2026-12-30-eden-detective-bureau.md).",
  "lore/the-castle-on-krilzat.md": "S13E01C01 (The Names Go By) is set at the Castle and establishes it; its prose says *the Castle* and *Krilzat* and never joins the two, and the joined form is in its first canon_facts line (story-bible/intake-2027-01-01-castle-on-krilzat.md, Chosen, not ruled).",
  "lore/eden-dock-ring.md": "S01E00C06 (The Time the Study Needs) sets a scene in a common room under the ring and is the first chapter whose prose says *dock ring*; it says *a dock ring* and *the ring*, never the possessive of the page's title, which the chapters first use in S04E02C01 (story-bible/intake-2027-01-02-eden-dock-ring.md, Chosen, not ruled).",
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
const archiveText = args.has("--archive-text");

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
    file: rel(file), body: prepareBody(parsed.content), comment_id: d.comment_id,
    // lines before the body's first line
    offset: String(parsed.orig).split(/\r?\n/).length - parsed.content.split(/\r?\n/).length,
  });
}
chapters.sort((a, b) => a.season - b.season || a.episode - b.episode || a.chapter - b.chapter);
const order = new Map(chapters.map((c, i) => [c.id, i]));

// The first chapter, in story order, whose body names the page.
function firstNaming(page, opts) {
  for (const c of chapters) {
    const hit = findNaming(c.body, { title: page.title, section: page.sectionPath, slug: page.slug }, opts);
    if (hit) return { id: c.id, file: c.file, line: c.offset + hit.line, kind: hit.kind, text: hit.text, at: hit.at };
  }
  return null;
}
const firstMention = (page) => { const m = firstNaming(page); return m && m.id; };

const pages = [];
for (const section of ARCHIVE) {
  for (const file of walk(section.dir)) {
    let d, parsed, raw;
    try { raw = fs.readFileSync(file, "utf8"); parsed = matter(raw); d = parsed.data; }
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
      raw, body: prepareBody(parsed.content),
      offset: raw.split(/\r?\n/).length - parsed.content.split(/\r?\n/).length,
    });
  }
}

if (checkOnly) {
  const lagging = [];
  let accepted = 0;
  for (const p of pages) {
    if (!p.revealed || !order.has(p.revealed)) continue;
    const ok = ACCEPTED[p.key];
    const lag = firstLag(chapters, { title: p.title, section: p.sectionPath, slug: p.slug }, p.revealed, ok ? ok.chapters : []);
    accepted += lag.accepted;
    if (!lag.hit) continue;
    const c = lag.chapter;
    lagging.push({ p, m: { id: c.id, file: c.file, line: c.offset + lag.hit.line, kind: lag.hit.kind, text: lag.hit.text, at: lag.hit.at } });
  }
  lagging.sort((a, b) => order.get(a.m.id) - order.get(b.m.id) || a.p.file.localeCompare(b.p.file));
  for (const { p, m } of lagging) {
    const from = Math.max(0, (m.at || 0) - 50);
    const snip = m.text.slice(from, from + 130).trim();
    console.warn(`warning: ${p.file}: revealed_by ${p.revealed}, but ${m.kind === "link" ? "linked" : "named"} earlier at ${m.file}:${m.line}: "${snip}"`);
  }
  if (lagging.length || accepted) console.log(`revelation ledger: ${lagging.length} page(s) named in the prose before their declared chapter (warning only, issue #2738)${accepted ? `; ${accepted} earlier naming(s) accepted as passing` : ""}.`);

  // The declared chapter never mentions the page (the Record Leaf case).
  const byId = new Map(chapters.map((c) => [c.id, c]));
  const unnamed = [];
  let unnamedAccepted = 0;
  for (const p of pages) {
    if (!p.revealed || !byId.has(p.revealed)) continue;
    if (findNaming(byId.get(p.revealed).body, { title: p.title, section: p.sectionPath, slug: p.slug }, { anyCase: true })) continue;
    if (NOT_NAMED_ACCEPTED[p.key]) { unnamedAccepted++; continue; }
    unnamed.push({ p, first: firstNaming(p, { anyCase: true }) });
  }
  unnamed.sort((a, b) => order.get(a.p.revealed) - order.get(b.p.revealed) || a.p.file.localeCompare(b.p.file));
  for (const { p, first } of unnamed) {
    const where = first ? `; first named at ${first.file}:${first.line}` : "; no chapter names it (a descriptive title, or not yet in the prose)";
    console.warn(`warning: ${p.file}: revealed_by ${p.revealed}, whose body never mentions "${p.title}"${where}`);
  }
  if (unnamed.length || unnamedAccepted) console.log(`revelation ledger: ${unnamed.length} page(s) whose declared chapter never mentions them (warning only, issue #2738)${unnamedAccepted ? `; ${unnamedAccepted} accepted` : ""}.`);
  console.log(failures ? `revelation ledger: ${failures} problem(s)` : `revelation ledger: every declared chapter exists (${pages.filter((p) => p.revealed).length} of ${pages.length} Archive pages revealed).`);
  process.exit(failures ? 1 : 0);
}

if (archiveText) {
  // A page's place in the reading: the first chapter it is listed under in
  // "In the Archive" (lib/archive-backlinks.js): its revealed_by or
  // revised_by, or a chapter its source cites.
  const position = (p) => {
    let best = null;
    const consider = (id) => { if (order.has(id) && (best == null || order.get(id) < order.get(best))) best = id; };
    for (const id of [p.revealed, ...p.revised]) if (id) consider(id);
    for (const c of chapters) if (chapterLinkTargets(c).some((t) => p.raw.includes(t))) consider(c.id);
    return best;
  };
  const targets = pages.filter((t) => t.revealed && order.has(t.revealed));
  const rows = [];
  for (const p of pages) {
    const at = position(p);
    if (!at) continue;
    for (const t of targets) {
      if (t === p || order.get(t.revealed) <= order.get(at)) continue;
      const hit = findNaming(p.body, { title: t.title, section: t.sectionPath, slug: t.slug });
      if (hit) rows.push({ p, at, t, line: p.offset + hit.line, kind: hit.kind });
    }
  }
  rows.sort((a, b) => order.get(a.at) - order.get(b.at) || a.p.file.localeCompare(b.p.file) || order.get(a.t.revealed) - order.get(b.t.revealed));
  console.log("ARCHIVE TEXT naming a page the prose reveals later (information only: the Archive is an additional point of view, not a spoiler)\n");
  for (const r of rows) console.log(`  ${r.p.file}:${r.line} (first listed under ${r.at}) ${r.kind === "link" ? "links" : "names"} ${r.t.title} (revealed_by ${r.t.revealed})`);
  console.log(`\n${rows.length} mention(s) in ${new Set(rows.map((r) => r.p.file)).size} Archive page(s).`);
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
