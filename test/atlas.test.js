// Unit tests for lib/atlas.js - which places the Atlas shows inside others.
// A place that silently dropped off the map would show on no other test.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const matter = require("gray-matter");

const { nestPlaces } = require("../lib/atlas.js");

const place = (title, within) => ({ data: within ? { title, within } : { title } });
const shape = (rows) => rows.map((r) => [r.place.data.title, r.inside.map((e) => e.data.title)]);

test("a place inside another is listed under it, and order is kept", () => {
  assert.deepEqual(shape(nestPlaces([place("Stand One", "Mars"), place("Mars"), place("Titan"), place("Stillwater", "Titan")])),
    [["Mars", ["Stand One"]], ["Titan", ["Stillwater"]]]);
});

test("a place whose parent this edition does not carry stands on its own", () => {
  assert.deepEqual(shape(nestPlaces([place("Stand One", "Mars"), place("Titan")])), [["Stand One", []], ["Titan", []]]);
});

test("a place two steps down is listed under the outermost", () => {
  assert.deepEqual(shape(nestPlaces([place("Grove", "Rift"), place("Rift", "Mars"), place("Mars")])), [["Mars", ["Grove", "Rift"]]]);
});

test("a loop loses nothing", () => {
  const got = nestPlaces([place("A", "B"), place("B", "A")]);
  assert.equal(got.reduce((n, r) => n + 1 + r.inside.length, 0), 2);
});

test("nothing in, nothing out", () => {
  assert.deepEqual(nestPlaces(undefined), []);
});

test("every `within:` in the lore names a mapped place in the same star system", () => {
  const dir = path.join(__dirname, "..", "src", "lore");
  const pages = fs.readdirSync(dir, { recursive: true }).filter((f) => String(f).endsWith(".md"))
    .map((f) => ({ file: String(f), data: matter(fs.readFileSync(path.join(dir, String(f)), "utf8")).data }));
  const places = new Map(pages.filter((p) => p.data.category === "Locations" && p.data.galaxy).map((p) => [p.data.title, p.data]));
  const nested = pages.filter((p) => p.data.within);
  assert.ok(nested.length > 0);
  for (const p of nested) {
    const parent = places.get(p.data.within);
    assert.ok(parent, `${p.file}: within "${p.data.within}" is not a mapped place`);
    assert.equal(parent.system, p.data.system, `${p.file}: within "${p.data.within}" is in another system`);
  }
});
