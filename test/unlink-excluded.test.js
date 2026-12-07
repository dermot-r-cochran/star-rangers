"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const { unlinkExcluded, normalisePath } = require("../lib/unlink-excluded");

const excluded = new Set(["/lore/communion-of-the-called/", "/threads/church-space/"]);

test("a link to an excluded page becomes a span that keeps the text and the path", () => {
  const html = '<p>See <a href="/star-rangers/lore/communion-of-the-called/">the Communion</a> today.</p>';
  assert.equal(
    unlinkExcluded(html, excluded),
    '<p>See <span class="gated-link" data-gated-url="/lore/communion-of-the-called/">the Communion</span> today.</p>'
  );
});

test("a link to an included page is left exactly as it was", () => {
  const html = '<a href="/star-rangers/lore/fellowship-of-light/" class="x">Fellowship</a>';
  assert.equal(unlinkExcluded(html, excluded), html);
});

test("fragments, queries and a missing trailing slash all resolve to the page", () => {
  for (const href of [
    "/star-rangers/threads/church-space/#faq",
    "/star-rangers/threads/church-space?x=1",
    "/star-rangers/threads/church-space",
  ]) {
    const out = unlinkExcluded(`<a href="${href}">Church Space</a>`, excluded);
    assert.match(out, /^<span class="gated-link" data-gated-url="\/threads\/church-space\/">Church Space<\/span>$/, href);
  }
});

test("attributes before and after href, and markup inside the anchor, are handled", () => {
  const html = '<a class="codex-card" href="/star-rangers/threads/church-space/" rel="x"><h2>Church <em>Space</em></h2></a>';
  assert.equal(
    unlinkExcluded(html, excluded),
    '<span class="gated-link" data-gated-url="/threads/church-space/"><h2>Church <em>Space</em></h2></span>'
  );
});

test("absolute and external links are never touched, even to the same path", () => {
  const html = '<a href="https://church-space.site/threads/church-space/">there</a> <a href="/other/threads/church-space/">here</a>';
  assert.equal(unlinkExcluded(html, excluded), html);
});

test("an empty set, or content with no anchors, returns the input untouched", () => {
  assert.equal(unlinkExcluded("<p>plain</p>", excluded), "<p>plain</p>");
  const html = '<a href="/star-rangers/threads/church-space/">x</a>';
  assert.equal(unlinkExcluded(html, new Set()), html);
});

test("normalisePath strips fragment and query and ensures the trailing slash", () => {
  assert.equal(normalisePath("/star-rangers/a/b#c"), "/star-rangers/a/b/");
  assert.equal(normalisePath("/star-rangers/a/b/?q"), "/star-rangers/a/b/");
});

test("a See also list drops the entries this edition cannot follow, and keeps the rest", () => {
  const ex = new Set(["/lore/a/", "/lore/b/"]);
  const html = '<p>See also: <a href="/star-rangers/lore/a/">A</a>, <a href="/star-rangers/lore/c/">C</a>, <a href="/star-rangers/lore/b/">B, the second</a>.</p>\n<p>Next</p>';
  assert.equal(unlinkExcluded(html, ex), '<p>See also: <a href="/star-rangers/lore/c/">C</a>.</p>\n<p>Next</p>');
});

test("a See also list with nothing left to follow is removed", () => {
  const ex = new Set(["/lore/a/", "/lore/b/"]);
  const html = '<p>See also: <a href="/star-rangers/lore/a/">A</a>, <a href="/star-rangers/lore/b/">B</a>.</p>\n<p>x</p>';
  assert.equal(unlinkExcluded(html, ex), "<p>x</p>");
});

test("a See also paragraph that is a sentence, not a list, keeps the name as plain text", () => {
  const ex = new Set(["/lore/a/"]);
  const out = unlinkExcluded('<p>See also: the <a href="/star-rangers/lore/a/">A</a> page for more.</p>', ex);
  assert.match(out, /the <span class="gated-link"[^>]*>A<\/span> page for more/);
});

// A DOTTED NAME THAT GOES NOWHERE IS DROPPED (Dermot, 2026-12-07): with a
// carrying domain and an edition that may link off its domain, the name is an
// optional link to the page there; without either, plain text.
const carried = new Map([["/lore/communion-of-the-called/", "fianilchruinne.com"], ["/threads/church-space/", "church-space.site"]]);

test("an off-site edition links the name to the page on the domain that carries it", () => {
  const html = '<p>See <a href="/star-rangers/lore/communion-of-the-called/#rites">the Communion</a> today.</p>';
  assert.equal(
    unlinkExcluded(html, carried, { offsite: true }),
    '<p>See <a class="offsite-link" href="https://fianilchruinne.com/lore/communion-of-the-called/#rites" title="Not in this edition. Read it on fianilchruinne.com">the Communion</a> today.</p>'
  );
  assert.match(unlinkExcluded('<a href="/star-rangers/threads/church-space">x</a>', carried, { offsite: true }), /href="https:\/\/church-space\.site\/threads\/church-space\/"/);
});

test("an edition that may not link off its domain gets plain text, even with a domain known", () => {
  const html = '<a href="/star-rangers/lore/communion-of-the-called/">the Communion</a>';
  assert.equal(unlinkExcluded(html, carried), '<span class="gated-link" data-gated-url="/lore/communion-of-the-called/">the Communion</span>');
  assert.equal(unlinkExcluded(html, carried, { offsite: false }), '<span class="gated-link" data-gated-url="/lore/communion-of-the-called/">the Communion</span>');
});

test("a See also list keeps an entry that now leads off-site", () => {
  const ex = new Map([["/lore/a/", "fianilchruinne.com"]]);
  const out = unlinkExcluded('<p>See also: <a href="/star-rangers/lore/a/">A</a>, <a href="/star-rangers/lore/c/">C</a>.</p>', ex, { offsite: true });
  assert.equal(out, '<p>See also: <a class="offsite-link" href="https://fianilchruinne.com/lore/a/" title="Not in this edition. Read it on fianilchruinne.com">A</a>, <a href="/star-rangers/lore/c/">C</a>.</p>');
});
