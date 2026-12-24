"use strict";

// The page counter (src/_data/counter.js) is off unless a build names an
// account, and the site never counts without saying so on the About page.

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const nunjucks = require("nunjucks");

const ROOT = path.join(__dirname, "..");
const read = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
const counterData = require("../src/_data/counter.js");

function counterFor(code) {
  const before = process.env.GOATCOUNTER_CODE;
  if (code === undefined) delete process.env.GOATCOUNTER_CODE;
  else process.env.GOATCOUNTER_CODE = code;
  try {
    return counterData();
  } finally {
    if (before === undefined) delete process.env.GOATCOUNTER_CODE;
    else process.env.GOATCOUNTER_CODE = before;
  }
}

const env = new nunjucks.Environment(null, { autoescape: true });
const tagFor = (counter) => env.renderString(read("src/_includes/counter.njk"), { counter }).trim();
const aboutFor = (counter, edition = {}) =>
  env.renderString(read("src/about/index.md").replace(/^---[\s\S]*?\n---\r?\n/, ""), {
    counter, edition, site: { name: "Test", url: "https://example.com/" }
  });

test("the counter is off, and adds nothing, when no account is named", () => {
  for (const code of [undefined, "", "  "]) {
    const counter = counterFor(code);
    assert.equal(counter.enabled, false);
    assert.equal(tagFor(counter), "");
    assert.doesNotMatch(aboutFor(counter), /what-this-site-counts/);
  }
});

test("a named account loads the pinned script with its integrity hash", () => {
  const tag = tagFor(counterFor(" Example "));
  assert.match(tag, /data-goatcounter="https:\/\/example\.goatcounter\.com\/count"/);
  assert.match(tag, /src="https:\/\/gc\.zgo\.at\/count\.v\d+\.js"/);
  assert.match(tag, /integrity="sha384-[A-Za-z0-9+/]{64}"/);
  assert.match(tag, /crossorigin="anonymous"/);
});

test("when it counts, the About page says so", () => {
  assert.match(aboutFor(counterFor("example")), /id="what-this-site-counts"/);
});

test("when it counts, the About page lets a reader opt out", () => {
  // The script reads this fragment as a page loads, so the link must lead to
  // another page: a same-page "#..." link would change the address and do nothing.
  assert.match(aboutFor(counterFor("example")), /href="https:\/\/example\.com\/#toggle-goatcounter"/);
  assert.doesNotMatch(aboutFor(counterFor("")), /toggle-goatcounter/);
});

test("an account name that is not one fails the build", () => {
  for (const bad of ["https://example.goatcounter.com", 'a" onload="x', "example.goatcounter.com"]) {
    assert.throws(() => counterFor(bad), /GOATCOUNTER_CODE/);
  }
});

test("base.njk includes the counter, and only the Pages workflow turns it on", () => {
  assert.match(read("src/_includes/base.njk"), /\{% include "counter\.njk" %\}/);
  assert.match(read(".github/workflows/deploy.yml"), /GOATCOUNTER_CODE: \$\{\{ vars\.GOATCOUNTER_CODE \}\}/);
  assert.doesNotMatch(read("scripts/cpanel-deploy.sh"), /GOATCOUNTER/);
});
