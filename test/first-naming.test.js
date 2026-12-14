// lib/first-naming.js: the rule the revelation ledger uses to find where the
// prose first names an Archive page (#2738). Each case is a false match or a
// real lag found in the 13 Dec 2026 review (#2801).
const test = require("node:test");
const assert = require("node:assert/strict");
const matter = require("gray-matter");
const { namesFor, prepareBody, findNaming, firstLag } = require("../lib/first-naming");

const interval = { title: "The Interval", section: "glossary", slug: "interval" };

test("a lowercase common word is not the term (S01E00C05, 'a week is the interval')", () => {
  assert.equal(findNaming("because a week is the interval after which a thing", interval), null);
});

test("the capitalised term is a naming", () => {
  const hit = findNaming("first line\nwhich side of the Interval set the clocks", interval);
  assert.equal(hit.line, 2);
  assert.equal(hit.kind, "name");
});

test("a link to the page counts, whatever its text", () => {
  const hit = findNaming("The [boundary](/star-rangers/lore/boundary-zones/) his post monitored", { title: "Boundary Zones and Concordant Edges", section: "lore", slug: "boundary-zones" });
  assert.equal(hit.kind, "link");
});

test("a link under a nested folder still matches the page's basename", () => {
  const hit = findNaming("see [the planet](/star-rangers/lore/planets/fliade/).", { title: "Fliade", section: "lore", slug: "fliade" });
  assert.equal(hit && hit.kind, "link");
});

test("front matter is not prose: a location line alone is no naming (S11E01, Fliade)", () => {
  const file = "---\ntitle: x\nlocation: \"Fliade — the deep networks\"\n---\n\nThe youngest went up past the margin.\n";
  assert.equal(findNaming(prepareBody(matter(file).content), { title: "Fliade", section: "lore", slug: "fliade" }), null);
});

test("an HTML comment (provenance notes) is not prose, and line numbers survive it", () => {
  const body = prepareBody("<!--\nOnly the Krenyi would be that long-lived\n-->\nSyra, a Krenyi analyst.");
  const hit = findNaming(body, { title: "Krenyi (Quiet-Built)", section: "glossary", slug: "krenyi" });
  assert.equal(hit.line, 4);
});

test("a capitalised passing naming is still found (S02E03C03, 'a Smart Pet's grade')", () => {
  const hit = findNaming("of about a Smart Pet's grade, certified by nobody", { title: "Smart Pet", section: "glossary", slug: "smart-pet" });
  assert.equal(hit && hit.kind, "name");
});

test("a one-word name at a sentence or line start says nothing", () => {
  const page = { title: "Interval", section: "glossary", slug: "interval" };
  assert.equal(findNaming("It stopped. Interval timing was off.", page), null);
  assert.equal(findNaming("Interval timing was off.", page), null);
  assert.ok(findNaming("across the Interval.", page));
});

test("names: title, before the colon and the parenthesis, without 'The', singular of a plural", () => {
  assert.deepEqual(namesFor("Counterpane: The Discrepant Archecluster").includes("Counterpane"), true);
  assert.deepEqual(namesFor("Krenyi (Quiet-Built)").includes("Krenyi"), true);
  assert.deepEqual(namesFor("The Oversight Council").includes("Oversight Council"), true);
  assert.deepEqual(namesFor("Pandoids").includes("Pandoid"), true);
  assert.deepEqual(namesFor("the"), []);
});

test("acceptance is per chapter: a later unaccepted naming before the declared chapter still warns", () => {
  const page = { title: "Etheric", section: "glossary", slug: "etheric" };
  const chapters = [
    { id: "a", body: "and the Etheric line, which was hers" },
    { id: "b", body: "because Etheric structure expressed through the substrate" },
    { id: "c", body: "down through the Etheric fault line" },
  ];
  const lag = firstLag(chapters, page, "c", ["a"]);
  assert.equal(lag.chapter.id, "b");
  assert.equal(lag.accepted, 1);
  assert.equal(firstLag(chapters, page, "c", ["a", "b"]).hit, null);
  assert.equal(firstLag(chapters, page, "a").hit, null);
});

test("anyCase: a lowercase multi-word name counts, a lowercase one-word name still does not (S01E01C03's 'in the interval')", () => {
  const leaf = { title: "Record Leaf", section: "glossary", slug: "record-leaf" };
  assert.equal(findNaming("She laid a record leaf on her knee", leaf), null);
  assert.ok(findNaming("She laid a record leaf on her knee", leaf, { anyCase: true }));
  assert.ok(findNaming("two Record Leaves, filed", leaf));
  assert.equal(findNaming("Rook waited in the interval.", interval, { anyCase: true }), null);
});

test("link text names the page it links to, not a page that shares its words", () => {
  const glossary = { title: "Boundary Zone", section: "glossary", slug: "boundary-zone" };
  const line = "[Boundary Zones](/star-rangers/lore/boundary-zones/).";
  assert.equal(findNaming(line, glossary), null);
  assert.equal(findNaming(line, { title: "Boundary Zones and Concordant Edges", section: "lore", slug: "boundary-zones" }).kind, "link");
  assert.ok(findNaming("the Boundary Zone, unlinked", glossary));
});
