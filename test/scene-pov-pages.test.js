// One scene-POV page per character per scene, on every tier.
//
// S18E07C01 scene 2 holds two blocks for Ailbhe, the second `tier=contemplative`.
// On a contemplative build both survive the tier gate, and before the fix each
// became its own entry at the same URL, which failed the church-space deploy on
// 10 Dec 2026 with Eleventy's DuplicatePermalinkOutputError. The data file now
// joins a character's blocks within a scene; this pins that on each tier.
const test = require("node:test");
const assert = require("node:assert");

function loadEntries(edition) {
  const saved = process.env.EDITION;
  if (edition) process.env.EDITION = edition;
  else delete process.env.EDITION;
  for (const key of Object.keys(require.cache)) {
    if (/[\\/](lib|src[\\/]_data)[\\/]/.test(key)) delete require.cache[key];
  }
  try {
    return require("../src/_data/scenePovPages.js")();
  } finally {
    if (saved === undefined) delete process.env.EDITION;
    else process.env.EDITION = saved;
  }
}

for (const edition of [null, "church-space"]) {
  test(`no two scene-POV entries share a URL (${edition || "default"} edition)`, () => {
    const seen = new Map();
    for (const entry of loadEntries(edition)) {
      seen.set(entry.url, (seen.get(entry.url) || 0) + 1);
    }
    const dupes = [...seen].filter(([, n]) => n > 1).map(([url]) => url);
    assert.deepStrictEqual(dupes, []);
  });
}

test("a character's gated block joins their ungated one on a contemplative build", () => {
  const url = "/seasons/s18/e07/s18e07c01/scene-2/ailbhe/";
  const general = loadEntries(null).find((e) => e.url === url);
  const contemplative = loadEntries("church-space").find((e) => e.url === url);
  assert.ok(general && contemplative);
  assert.strictEqual(contemplative.tier, null);
  assert.ok(contemplative.html.length > general.html.length);
  assert.ok(contemplative.html.startsWith(general.html));
  assert.deepStrictEqual(contemplative.sceneCharacters.map((c) => c.id), ["ailbhe", "orsava"]);
});
