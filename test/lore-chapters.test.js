"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const { findLoreChapters, linksToPage } = require("../lib/lore-chapters");

const ch = (id, extra = {}) => ({
  id,
  comment_id: `${id}-thread`,
  title: `Chapter ${id}`,
  url: `/seasons/s${id.slice(1, 3)}/e${id.slice(4, 6)}/${id}/`,
  related: [],
  raw: "",
  ...extra,
});

const page = (extra = {}) => ({ title: "Drithane", url: "/lore/planets/drithane/", raw: "", ...extra });

test("revealed_by and revised_by name chapters", () => {
  const out = findLoreChapters(page({ revealedBy: "s01e01c01", revisedBy: ["s02e01c01"] }),
    [ch("s01e01c01"), ch("s02e01c01"), ch("s03e01c01")]);
  assert.deepEqual(out.map((c) => [c.id, c.relation]), [["s01e01c01", "revealed"], ["s02e01c01", "revised"]]);
});

test("a chapter's related: list names the page by exact title only", () => {
  const out = findLoreChapters(page(), [ch("s01e01c01", { related: ["Drithane"] }), ch("s01e01c02", { related: ["drithane"] })]);
  assert.deepEqual(out.map((c) => c.id), ["s01e01c01"]);
  assert.equal(out[0].relation, "named");
});

test("a chapter linking to the page is listed, a longer path is not", () => {
  const out = findLoreChapters(page(), [
    ch("s01e01c01", { raw: "the [world](/star-rangers/lore/planets/drithane/#sky)" }),
    ch("s01e01c02", { raw: "[x](/star-rangers/lore/planets/drithane-moons/)" }),
  ]);
  assert.deepEqual(out.map((c) => [c.id, c.relation]), [["s01e01c01", "links"]]);
});

test("the page citing a chapter by URL or /c/ alias lists it", () => {
  const out = findLoreChapters(page({ raw: "see /star-rangers/c/s01e01c02-thread/ and /star-rangers/seasons/s01/e01/s01e01c03/" }),
    [ch("s01e01c01"), ch("s01e01c02"), ch("s01e01c03")]);
  assert.deepEqual(out.map((c) => [c.id, c.relation]), [["s01e01c02", "cited"], ["s01e01c03", "cited"]]);
});

test("one relation per chapter, strongest first, in the order given", () => {
  const out = findLoreChapters(page({ revealedBy: "s02e01c01", raw: "/seasons/s02/e01/s02e01c01/" }),
    [ch("s02e01c01", { related: ["Drithane"] }), ch("s01e01c01", { related: ["Drithane"] })]);
  assert.deepEqual(out.map((c) => [c.id, c.relation]), [["s02e01c01", "revealed"], ["s01e01c01", "named"]]);
});

test("nothing qualifies, nothing is listed; a chapter the build excludes is never passed in", () => {
  assert.deepEqual(findLoreChapters(page(), [ch("s01e01c01")]), []);
  assert.deepEqual(findLoreChapters(null, [ch("s01e01c01")]), []);
});

test("linksToPage needs a link-shaped path", () => {
  assert.equal(linksToPage("plain text /lore/planets/drithane/ mention", "/lore/planets/drithane/"), false);
  assert.equal(linksToPage('<a href="/lore/planets/drithane/">', "/lore/planets/drithane/"), true);
});
