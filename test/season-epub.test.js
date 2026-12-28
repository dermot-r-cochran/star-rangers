const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const zlib = require("node:zlib");
const { buildSeasonEpub, chapterHtml, zip, STILLS } = require("../lib/season-epub");
const { parseSeasonBack } = require("../lib/season-back");

// Reads a zip back through its central directory, checking each local header.
function unzip(buf) {
  const end = buf.lastIndexOf(Buffer.from("PK\x05\x06", "latin1"));
  let at = buf.readUInt32LE(end + 16);
  const files = new Map();
  for (let i = 0; i < buf.readUInt16LE(end + 10); i++) {
    assert.strictEqual(buf.toString("latin1", at, at + 4), "PK\x01\x02");
    const method = buf.readUInt16LE(at + 10), size = buf.readUInt32LE(at + 20), full = buf.readUInt32LE(at + 24);
    const nameLen = buf.readUInt16LE(at + 28), local = buf.readUInt32LE(at + 42);
    const name = buf.toString("utf8", at + 46, at + 46 + nameLen);
    assert.strictEqual(buf.toString("latin1", local, local + 4), "PK\x03\x04");
    const start = local + 30 + buf.readUInt16LE(local + 26) + buf.readUInt16LE(local + 28);
    const data = buf.subarray(start, start + size);
    const raw = method ? zlib.inflateRawSync(data) : data;
    assert.strictEqual(raw.length, full);
    files.set(name, { method, raw });
    at += 46 + nameLen + buf.readUInt16LE(at + 30) + buf.readUInt16LE(at + 32);
  }
  return files;
}

const povs = [{ id: "ann", label: "Ann Lee (Human)" }, { id: "deep", label: "Deep One (Human)" }];
const noImages = () => assert.fail("no picture expected");

test("a chapter keeps its words, names its viewpoints and loses its links", () => {
  const html = chapterHtml("::::: scene 1\n\n::: pov ann\n\nShe read [*The Log*](/star-rangers/codex/log/) & went.\n\n:::\n\n:::::\n\n::::: scene 2\n\n::: pov ann\n\nLater.\n\n:::\n\n:::::\n", { povs, addImage: noImages });
  assert.match(html, /<h2 class="pov">Ann Lee<\/h2>/);
  assert.match(html, /<p>She read <em>The Log<\/em> &amp; went\.<\/p>/);
  assert.doesNotMatch(html, /<a |:::/);
  assert.strictEqual(html.match(/class="break"/g).length, 1);
});

test("a viewpoint above the build's tier is left out, and what follows it is kept", () => {
  const raw = "::: pov deep tier=contemplative\n\nHidden.\n\n:::\n\n::: pov ann\n\nShown.\n\n:::\n";
  const general = chapterHtml(raw, { povs, buildTier: "general", addImage: noImages });
  assert.doesNotMatch(general, /Hidden|Deep One/);
  assert.match(general, /Shown/);
  assert.match(chapterHtml(raw, { povs, buildTier: "contemplative", addImage: noImages }), /Hidden/);
});

test("a film goes with its caption unless its still is a picture the chapter lacks", () => {
  const film = (poster) => `Before.\n\n<video controls poster="/star-rangers/video/${poster}">\n  <a href="x">Download</a>\n</video>\n\n*Ten seconds.*\n\nAfter.\n`;
  const without = chapterHtml(film("some-other-poster.jpg"), { addImage: noImages });
  assert.doesNotMatch(without, /Ten seconds|Download/);
  assert.match(without, /Before[\s\S]*After/);
  const kept = chapterHtml(film([...STILLS][0]), { addImage: () => "still.jpg" });
  assert.match(kept, /src="still\.jpg"[\s\S]*Ten seconds/);
});

test("an unknown block stops the build rather than printing its fence", () => {
  assert.throws(() => chapterHtml("::: aside\n\nx\n\n:::\n", { addImage: noImages }), /unknown block/);
});

test("the zip stores its first entry and survives a round trip", () => {
  const files = unzip(zip([["mimetype", "application/epub+zip"], ["é.txt", "fada ".repeat(200)]]));
  assert.strictEqual(files.get("mimetype").method, 0);
  assert.strictEqual(files.get("é.txt").raw.toString(), "fada ".repeat(200));
});

test("a season book lists every file, dates itself and is the same twice", () => {
  const srcDir = fs.mkdtempSync(path.join(os.tmpdir(), "epub-"));
  fs.mkdirSync(path.join(srcDir, "images", "chapters"), { recursive: true });
  fs.writeFileSync(path.join(srcDir, "images", "chapters", "a.jpg"), "jpeg");
  const chapter = (c, more) => ({ id: `s99e01c0${c}`, episode: 1, chapter: c, title: `Part "${c}"`, timestamp: "T", location: "L", povs, raw: "::: pov ann\n\nText.\n\n:::\n", ...more });
  const build = () => buildSeasonEpub({ season: 99, updated: "2026-12-28", siteName: "Site", siteUrl: "https://example.org/seasons/s99/", srcDir, chapters: [chapter(1, { image: "a.jpg", imageAlt: "A \"b\"" }), chapter(2)] });
  const book = build();
  assert.ok(book.equals(build()));
  const files = unzip(book);
  assert.strictEqual([...files.keys()][0], "mimetype");
  const opf = files.get("OEBPS/content.opf").raw.toString();
  const listed = [...opf.matchAll(/href="([^"]+)"/g)].map((m) => `OEBPS/${m[1]}`).sort();
  assert.deepStrictEqual(listed, [...files.keys()].filter((f) => f.startsWith("OEBPS/") && !f.endsWith(".opf")).sort());
  assert.match(files.get("OEBPS/title.xhtml").raw.toString(), /Updated 28 December 2026/);
  assert.match(files.get("OEBPS/nav.xhtml").raw.toString(), /Episode 1[\s\S]*s99e01c02\.xhtml/);
  fs.rmSync(srcDir, { recursive: true });
});

test("the contents number every episode, whether it has one chapter or several", () => {
  const ch = (episode, chapter, title) => ({ id: `s99e0${episode}c0${chapter}`, episode, chapter, title, timestamp: "T", location: "L", povs, raw: "Text.\n" });
  const files = unzip(buildSeasonEpub({ season: 99, updated: "2026-12-28", siteName: "Site", siteUrl: "https://example.org/", srcDir: os.tmpdir(), chapters: [ch(1, 1, "One"), ch(1, 2, "Two"), ch(2, 1, "Alone")] }));
  const nav = files.get("OEBPS/nav.xhtml").raw.toString();
  assert.match(nav, /<span>Episode 1<\/span><ol><li><a href="s99e01c01\.xhtml">1\. One<\/a>/);
  assert.match(nav, /<li><a href="s99e02c01\.xhtml">Episode 2: Alone<\/a><\/li>/);
});

test("a book's title gives the season number first, so a library sorts in order", () => {
  const chapters = [{ id: "s99e01c01", episode: 1, chapter: 1, title: "One", timestamp: "T", location: "L", povs, raw: "Text.\n" }];
  const titleOf = (season) => unzip(buildSeasonEpub({ season, updated: "2026-12-28", siteName: "Site", siteUrl: "https://example.org/", srcDir: os.tmpdir(), chapters })).get("OEBPS/content.opf").raw.toString().match(/<dc:title>(.*?)<\/dc:title>/)[1];
  assert.strictEqual(titleOf(4), "Site: Season 4");
  assert.strictEqual(titleOf(24), "Site: Season 24, The Second Showing");
  assert.strictEqual(titleOf(0), "Site: Season 0, Founding Era");
});

test("the back section follows the last chapter and is in both contents lists", () => {
  const back = parseSeasonBack("<!-- note -->\n## People\n\n- **Ann Lee**: Mends doors & stairs.\n\n## Words\n- **The lean**: How a wall stands.\n");
  const chapters = [{ id: "s99e01c01", episode: 1, chapter: 1, title: "One", timestamp: "T", location: "L", povs, raw: "Text.\n" }];
  const build = (more) => unzip(buildSeasonEpub({ season: 99, updated: "2026-12-28", siteName: "Site", siteUrl: "https://example.org/", srcDir: os.tmpdir(), chapters, ...more }));
  const files = build({ back });
  assert.match(files.get("OEBPS/back.xhtml").raw.toString(), /<dt>Ann Lee<\/dt><dd>Mends doors &amp; stairs\.<\/dd>/);
  assert.match(files.get("OEBPS/content.opf").raw.toString(), /idref="s99e01c01"\/><itemref idref="back"\/><\/spine>/);
  assert.match(files.get("OEBPS/nav.xhtml").raw.toString(), /href="back\.xhtml">People, places and words/);
  assert.match(files.get("OEBPS/toc.ncx").raw.toString(), /playOrder="2"[^]*src="back\.xhtml"/);
  assert.ok(![...build().keys()].includes("OEBPS/back.xhtml"));
});

test("a back list that cannot be read stops the build", () => {
  assert.throws(() => parseSeasonBack("- **Ann**: No heading.\n"), /line 1/);
  assert.throws(() => parseSeasonBack("## People\nAnn mends doors.\n"), /line 2/);
  assert.throws(() => parseSeasonBack("## People\n"), /no entries/);
});
