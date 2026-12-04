"use strict";

// The cPanel editions send a Content-Security-Policy (src/static/.htaccess)
// whose script-src allows 'self' and named hosts only, with no 'unsafe-inline'.
// An inline executable <script> in a layout is therefore blocked on every
// edition, silently: the reading-mode restore in base.njk was, until
// 2026-12-04. JSON-LD blocks are data, not script, and CSP leaves them alone.
// The early reading-mode script is pinned too, run in a vm against a stub
// document.

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const INCLUDES = path.join(__dirname, "..", "src", "_includes");

test("no layout carries an inline executable <script>", () => {
  const offenders = [];
  for (const name of fs.readdirSync(INCLUDES).filter((f) => f.endsWith(".njk"))) {
    const text = fs.readFileSync(path.join(INCLUDES, name), "utf8").replace(/\{#[\s\S]*?#\}/g, "");
    for (const tag of text.match(/<script\b[^>]*>/gi) || []) {
      if (/\bsrc\s*=/i.test(tag)) continue;
      if (/type\s*=\s*["']application\/ld\+json["']/i.test(tag)) continue;
      offenders.push(`${name}: ${tag}`);
    }
  }
  assert.deepEqual(offenders, [], "inline scripts are blocked by the editions' CSP; move them to src/js/");
});

test("no layout carries an inline event handler", () => {
  const offenders = [];
  for (const name of fs.readdirSync(INCLUDES).filter((f) => f.endsWith(".njk"))) {
    const text = fs.readFileSync(path.join(INCLUDES, name), "utf8").replace(/\{#[\s\S]*?#\}/g, "");
    for (const m of text.match(/<[a-z][^>]*\son[a-z]+\s*=/gi) || []) offenders.push(`${name}: ${m}`);
  }
  assert.deepEqual(offenders, []);
});

const EARLY = fs.readFileSync(path.join(__dirname, "..", "src", "js", "presentation-early.js"), "utf8");

function run({ modes, stored, storageThrows = false }) {
  const attrs = { "data-presentation": "story", "data-presentation-modes": modes };
  const document = {
    documentElement: {
      getAttribute: (k) => (k in attrs ? attrs[k] : null),
      setAttribute: (k, v) => { attrs[k] = v; }
    }
  };
  const localStorage = {
    getItem: () => { if (storageThrows) throw new Error("denied"); return stored; }
  };
  vm.runInNewContext(EARLY, { document, window: { localStorage } });
  return attrs["data-presentation"];
}

test("presentation-early applies a stored mode that the edition lists", () => {
  assert.equal(run({ modes: "story primer archive contemplative", stored: "archive" }), "archive");
});

test("presentation-early ignores an unknown or empty stored mode", () => {
  assert.equal(run({ modes: "story primer archive contemplative", stored: "retired-mode" }), "story");
  assert.equal(run({ modes: "story primer", stored: null }), "story");
  assert.equal(run({ modes: "", stored: "archive" }), "story");
});

test("presentation-early keeps the edition's mode when storage throws", () => {
  assert.equal(run({ modes: "story archive", stored: "archive", storageThrows: true }), "story");
});

test("base.njk loads presentation-early.js without defer or async, and emits the mode list", () => {
  const base = fs.readFileSync(path.join(INCLUDES, "base.njk"), "utf8");
  const tag = base.match(/<script[^>]*presentation-early\.js[^>]*>/);
  assert.ok(tag, "base.njk must load presentation-early.js");
  assert.doesNotMatch(tag[0], /\b(defer|async)\b/);
  assert.match(base, /data-presentation-modes="\{\{ presentationModeIds \| join\(' '\) \}\}"/);
});
