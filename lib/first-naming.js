// Where the prose first names an Archive page: the matching rule behind the
// revelation ledger's lag warning (issue #2738).
//
// `revealed_by` is the chapter whose prose first establishes a page's
// subject. A page whose declared chapter comes after an earlier chapter that
// already names the subject is out of step with the prose. Finding that by
// machine has three known false matches, so the rule is narrow on purpose:
//
//   - Case matters. "a week is the interval" (S01E00C05) is not the Interval;
//     the glossary's terms are proper nouns in the prose, so only the
//     capitalised form counts. A one-word name at the start of a sentence,
//     a line or a quotation is skipped, because capitals there say nothing.
//   - Only the chapter body counts. The `location:`, `canon_facts:` and
//     `related:` front matter name places before the prose does (Fliade in
//     S11E01's location line); gray-matter's `content` excludes all of it.
//     HTML comments (provenance notes) are blanked too, keeping line numbers.
//   - A link to the page is the strongest signal and always counts.
//
// What it cannot tell is a passing mention from one that establishes the
// subject. That is a judgement, which is why the ledger warns and does not
// fail.

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

// The names a page goes by in the prose: its title, the part before a colon
// ("Counterpane: The Discrepant Archecluster"), the part before a
// parenthesis ("Krenyi (Quiet-Built)"), each with and without a leading
// "The". Names under four letters, or with no capital, are dropped.
function namesFor(title) {
  const t = String(title || "").trim();
  const bases = new Set([t, t.split(":")[0], t.replace(/\s*\([^)]*\)\s*$/, "")]);
  const out = new Set();
  for (let b of bases) {
    b = b.trim();
    if (!b) continue;
    for (const n of [b, b.replace(/^The\s+/, "")]) {
      out.add(n);
      // a plural title is met in the singular ("Pandoids", "a Pandoid")
      if (/[^s]s$/.test(n)) out.add(n.slice(0, -1));
    }
  }
  return [...out].filter((n) => n.length >= 4 && /[A-Z]/.test(n)).sort((a, b) => b.length - a.length);
}

// Blank HTML comments, keeping every newline so line numbers hold.
function prepareBody(content) {
  return String(content || "").replace(/<!--[\s\S]*?-->/g, (m) => m.replace(/[^\n]/g, " "));
}

// A one-word capitalised match here says nothing: sentence, line, list item,
// heading or quotation start.
const OPENING = /(^|[.!?:;—]\s+|^\s*(?:[-*>#]+\s*)+|["“‘*_(\[]\s*)$/;

// The first line of `body` that names the page, or null.
// section: "lore" | "glossary" | "codex"; slug: the file's basename.
function findNaming(body, { title, section, slug }) {
  const names = namesFor(title).map((n) => ({ n, re: new RegExp("(^|[^\\p{L}\\p{N}])(" + esc(n) + ")s?(?![\\p{L}\\p{N}])", "gu"), single: !/\s/.test(n) }));
  const link = section && slug ? new RegExp("/" + esc(section) + "/(?:[a-z0-9-]+/)*" + esc(slug) + "/?(?:[#)\\s]|$)") : null;
  const lines = String(body).split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    const ln = lines[i];
    const lm = link && link.exec(ln);
    if (lm) return { line: i + 1, kind: "link", text: ln, at: Math.max(0, ln.lastIndexOf("[", lm.index)) };
    for (const { re, single } of names) {
      re.lastIndex = 0;
      let m;
      while ((m = re.exec(ln))) {
        const before = ln.slice(0, m.index + m[1].length);
        if (single && OPENING.test(before)) continue;
        return { line: i + 1, kind: "name", text: ln, at: m.index + m[1].length };
      }
    }
  }
  return null;
}

// The first chapter before `declared` (an id in `chapters`, which are in
// story order and carry `id` and a prepared `body`) that names the page and
// is not in `accepted`. Returns { chapter, hit } for it, or { hit: null };
// `accepted` counts the accepted chapters passed over on the way.
function firstLag(chapters, page, declared, accepted = []) {
  const skip = new Set(accepted);
  let passed = 0;
  for (const c of chapters) {
    if (c.id === declared) break;
    const hit = findNaming(c.body, page);
    if (!hit) continue;
    if (skip.has(c.id)) { passed++; continue; }
    return { chapter: c, hit, accepted: passed };
  }
  return { hit: null, accepted: passed };
}

module.exports = { namesFor, prepareBody, findNaming, firstLag };
