"use strict";

// The page counter (src/_data/counter.js) is off unless a build names an
// account or is one of this project's own editions, and the site never counts without saying so on the About page.

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const nunjucks = require("nunjucks");

const ROOT = path.join(__dirname, "..");
const read = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
const { EDITIONS } = require("../lib/editions");
const counterData = require("../src/_data/counter.js");

const VARS = ["GOATCOUNTER_CODE", "SITE_DOMAIN", "SITE_NOINDEX"];

function counterWith(vars) {
  const before = VARS.map((k) => process.env[k]);
  VARS.forEach((k) => { if (vars[k] === undefined) delete process.env[k]; else process.env[k] = vars[k]; });
  try {
    return counterData();
  } finally {
    VARS.forEach((k, i) => { if (before[i] === undefined) delete process.env[k]; else process.env[k] = before[i]; });
  }
}
const counterFor = (code) => counterWith({ GOATCOUNTER_CODE: code });

const env = new nunjucks.Environment(null, { autoescape: true });
const tagFor = (counter) => env.renderString(read("src/_includes/counter.njk"), { counter, page: { url: "/start/" } }).trim();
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

test("an edition counts under its own domain, unless its About page is its own", () => {
  for (const edition of EDITIONS) {
    for (const domain of edition.domains || []) {
      const counter = counterWith({ SITE_DOMAIN: domain });
      assert.equal(counter.enabled, !edition.about, domain);
      if (!counter.enabled) continue;
      const settings = tagFor(counter).match(/data-goatcounter-settings="([^"]*)"/)[1].replace(/&quot;/g, '"');
      assert.deepEqual(JSON.parse(settings), { path: `/${domain}/start/` });
    }
  }
});

test("the canonical site's paths carry no domain", () => {
  const counter = counterWith({ GOATCOUNTER_CODE: "example", SITE_DOMAIN: "fianilchruinne.com" });
  assert.doesNotMatch(tagFor(counter), /data-goatcounter-settings/);
});

test("staging builds and unregistered domains never count", () => {
  assert.equal(counterWith({ SITE_DOMAIN: "sciencefiction.site", SITE_NOINDEX: "true" }).enabled, false);
  assert.equal(counterWith({ SITE_DOMAIN: "someone-elses-fork.example" }).enabled, false);
});

test("the editions' Content-Security-Policy allows the counter's two hosts", () => {
  const counter = counterWith({ SITE_DOMAIN: "sciencefiction.site" });
  const csp = read("src/static/.htaccess").match(/Content-Security-Policy "([^"]*)"/)[1];
  const allows = (name, url) =>
    csp.split(";").map((d) => d.trim().split(/\s+/)).find((d) => d[0] === name).includes(new URL(url).origin);
  assert.ok(allows("script-src", counter.script));
  assert.ok(allows("connect-src", counter.endpoint));
});

test("base.njk includes the counter, and the Pages workflow passes its account", () => {
  assert.match(read("src/_includes/base.njk"), /\{% include "counter\.njk" %\}/);
  assert.match(read(".github/workflows/deploy.yml"), /GOATCOUNTER_CODE: \$\{\{ vars\.GOATCOUNTER_CODE \}\}/);
});
