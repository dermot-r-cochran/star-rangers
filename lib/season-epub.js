"use strict";
// Season books (Dermot, 28 December 2026: "for a pure read through the epub
// works great and should be made for each season"). Each season's published
// chapters as one EPUB 3 file, made by the build from the same chapter files
// the pages are made from, so a book is never a second copy to keep in step.
// It is offered on the season's own page (src/_includes/season-nav.njk).
//
// ON ONLY WHERE THE BUILD ASKS: SITE_BOOKS=1, set in
// .github/workflows/deploy.yml for the canonical site. The books are about
// 60 MB together, which is not worth copying to every cPanel clone, and an
// ordinary local build or npm test does not want the wait. Off, seasonBook()
// returns null and the page says nothing.
//
// What a book holds: a cover (src/images/books/sNN.jpg, optional), a title
// page with the date the season last changed, contents, then the chapters
// with their pictures. Decided by him the same day: links become plain text;
// films stay on the site; a film's still goes in only where it is a different
// picture from the chapter's own (STILLS). It holds what THIS build shows: the
// caller passes the build's filtered chapters, and a tier-marked POV block
// above the build's tier is left out, as on the page. After the last chapter
// comes "People, places and words", a short hand-written list that gives no
// ending away (lib/season-back.js), where the season has one.
//
// No dependency: an EPUB is a zip, and zip() below writes one with node:zlib.
// The bytes depend only on the content and the date, so a rebuild with
// nothing changed makes the same file.

const fs = require("fs");
const path = require("path");
const zlib = require("zlib");
const { execFileSync } = require("child_process");
const markdownIt = require("markdown-it");
const { parsePovInfo, povTierVisible } = require("./markdown-containers");
const { povButtonName } = require("./pov-button-name");

const SRC = path.join(__dirname, "..", "src");
const pad = (n) => String(n).padStart(2, "0");
const esc = (s) => String(s == null ? "" : s)
  .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

// Seasons with a title of their own in their page's introduction. The rest
// are "Season N"; Season 0 is the Founding Era, as on its page.
const TITLES = {
  0: "Founding Era", 20: "The Return Book", 21: "The Measure", 22: "A Half Abroad",
  23: "The Humans File", 24: "The Second Showing", 25: "Somebody to Come To"
};

// Film stills that differ from the chapter's own picture, compared by eye on
// 28 December 2026. Any other film is left out with its caption.
const STILLS = new Set([
  "a-name-the-charter-didnt-print-poster.jpg", "the-tide-of-lights-poster.jpg",
  "the-light-on-the-girder-poster.jpg", "the-kettle-poster.jpg"
]);

const md = markdownIt({ html: true, xhtmlOut: true });

function crc32(buf) {
  let c = ~0;
  for (let i = 0; i < buf.length; i++) c = CRC[(c ^ buf[i]) & 255] ^ (c >>> 8);
  return ~c >>> 0;
}
const CRC = Array.from({ length: 256 }, (_, n) => {
  for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1;
  return n >>> 0;
});

// entries: [name, Buffer|string][]. The first is stored, as EPUB asks of
// `mimetype`; so are JPEGs, which do not compress. Fixed 1980 timestamps.
function zip(entries) {
  const parts = [], central = [];
  let offset = 0;
  entries.forEach(([name, content], index) => {
    const raw = Buffer.from(content);
    const store = index === 0 || /\.(jpe?g|png|webp)$/i.test(name);
    const data = store ? raw : zlib.deflateRawSync(raw, { level: 9 });
    const file = Buffer.from(name, "utf8");
    const head = Buffer.alloc(26);
    head.writeUInt16LE(20, 0);
    head.writeUInt16LE(0x0800, 2);
    head.writeUInt16LE(store ? 0 : 8, 4);
    head.writeUInt16LE(0, 6);
    head.writeUInt16LE(0x21, 8);
    head.writeUInt32LE(crc32(raw), 10);
    head.writeUInt32LE(data.length, 14);
    head.writeUInt32LE(raw.length, 18);
    head.writeUInt16LE(file.length, 22);
    parts.push(Buffer.from("PK\x03\x04", "latin1"), head, file, data);
    const tail = Buffer.alloc(14);
    tail.writeUInt32LE(offset, 10);
    central.push(Buffer.from("PK\x01\x02\x14\x00", "latin1"), head, tail, file);
    offset += 30 + file.length + data.length;
  });
  const dir = Buffer.concat(central);
  const end = Buffer.alloc(22);
  end.write("PK\x05\x06", 0, "latin1");
  end.writeUInt16LE(entries.length, 8);
  end.writeUInt16LE(entries.length, 10);
  end.writeUInt32LE(dir.length, 12);
  end.writeUInt32LE(offset, 16);
  return Buffer.concat([...parts, dir, end]);
}

// A chapter's Markdown body as XHTML. addImage(srcRelativePath) returns the
// picture's name inside the book.
function chapterHtml(raw, { povs = [], buildTier = "general", addImage }) {
  const picture = (file, alt) =>
    `\n\n<div class="pic"><img src="${esc(addImage(file))}" alt="${esc(alt)}"/></div>\n\n`;
  const body = String(raw).replace(/\r\n/g, "\n")
    .replace(/<!--[\s\S]*?-->/g, "")
    .replace(/<video[\s\S]*?<\/video>(?:\s*(\*[^\n]*\*)(?=\n|$))?/g, (all, caption) => {
      const poster = (all.match(/poster="\/star-rangers\/video\/([^"]+)"/) || [])[1];
      return STILLS.has(poster) ? picture(`video/${poster}`, "A still from the film") + (caption || "") : "";
    })
    .replace(/!\[([^\]]*)\]\(\/star-rangers\/([^)\s]+)[^)]*\)/g, (_, alt, file) => picture(file, alt))
    .replace(/(?<!!)\[([^\]]+)\]\((?:[^()\s]|\([^()]*\))*\)/g, "$1");
  const out = [];
  let text = [], scenes = 0, dropping = false;
  const flush = () => {
    if (!dropping && text.join("").trim()) out.push(md.render(text.join("\n")));
    text = [];
  };
  for (const line of body.split("\n")) {
    const fence = line.match(/^:{3,}\s*(.*)$/);
    if (!fence) { text.push(line); continue; }
    flush();
    if (/^scene\s/.test(fence[1])) {
      scenes += 1;
      if (scenes > 1) out.push('<p class="break">*</p>\n');
    } else if (/^pov\s/.test(fence[1])) {
      const info = parsePovInfo(fence[1]);
      if (!info) throw new Error(`season-epub: cannot read the block "${line}"`);
      dropping = !povTierVisible(info.tier, buildTier);
      if (!dropping) {
        const pov = povs.find((p) => p && String(p.id).toLowerCase() === info.id.toLowerCase());
        out.push(`<h2 class="pov">${esc(povButtonName((pov && pov.label) || info.id))}</h2>\n`);
      }
    } else if (fence[1] === "") {
      dropping = false;
    } else {
      throw new Error(`season-epub: unknown block "${line}"`);
    }
  }
  flush();
  return out.join("");
}

const CSS = `body{margin:0 5%;line-height:1.5}p{margin:0;text-indent:1.4em}
h1{font-size:1.6em;text-align:center;font-weight:normal;margin:2.5em 0 .4em}
.ep,.when{text-align:center;text-indent:0;font-size:.85em;font-style:italic}.ep{margin-top:2em;font-style:normal}
h2.pov{font-size:1em;font-weight:normal;font-variant:small-caps;letter-spacing:.05em;text-align:center;margin:2em 0 1em;page-break-after:avoid;break-after:avoid}
h2.pov+p,.break+p,.front p,li p,blockquote p{text-indent:0}.break{text-align:center;text-indent:0;margin:1.6em 0 0}
.pic{text-align:center;margin:1.5em 0}.pic img{max-width:100%;max-height:80vh}blockquote{margin:1em 1.4em}
.front{text-align:center;margin-top:20%}.front p{margin:1em 0}.cover{margin:0;text-align:center}.cover img{max-width:100%;max-height:100vh}
dt{font-weight:bold;margin-top:.7em;page-break-after:avoid;break-after:avoid}dd{margin:0 0 0 1.2em}
nav ol{list-style:none;padding:0}nav li{margin:.6em 0}nav li ol{padding-left:1.4em}
`;

const page = (title, body, attrs = "") => `<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-IE" xml:lang="en-IE"><head><title>${esc(title)}</title><link rel="stylesheet" type="text/css" href="book.css"/></head><body${attrs}>${body}</body></html>`;

const longDate = (iso) => new Date(`${iso}T12:00:00Z`)
  .toLocaleDateString("en-IE", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

const BACK_TITLE = "People, places and words";
const backHtml = (groups) => `<h1>${BACK_TITLE}</h1><p class="when">A short list to dip into. It leaves out how anything turns out.</p>${groups
  .map((g) => `<h2 class="pov">${esc(g.heading)}</h2><dl>${g.entries.map((e) => `<dt>${esc(e.term)}</dt><dd>${esc(e.text)}</dd>`).join("")}</dl>`).join("")}`;

// season: number. chapters: [{ id, episode, chapter, title, timestamp,
// location, image, imageAlt, povs, raw }] in story order. back: the season's list (lib/season-back.js) or null.
function buildSeasonEpub({ season, chapters, updated, siteName, siteUrl, buildTier, back = null, srcDir = SRC }) {
  const n = Number(season);
  const title = TITLES[n] || `Season ${n}`;
  const named = TITLES[n] && n !== 0;
  // A reading app sorts by title, so a named season's number comes before its name.
  const listed = `${siteName}: Season ${n}${TITLES[n] ? `, ${TITLES[n]}` : ""}`;
  const images = new Map(); // src-relative path -> name in the book
  const addImage = (file) => {
    if (!images.has(file)) images.set(file, `img${pad(images.size + 1)}-${path.posix.basename(file)}`);
    return images.get(file);
  };
  const docs = [];
  const coverFile = path.join(srcDir, "images", "books", `s${pad(n)}.jpg`);
  const cover = fs.existsSync(coverFile) ? fs.readFileSync(coverFile) : null;
  if (cover) docs.push(["cover", page("Cover", `<div><img src="cover.jpg" alt="${esc(`${siteName}: ${title}`)}"/></div>`, ' class="cover"')]);
  docs.push(["title", page(title, `<div class="front"><h1>${esc(title)}</h1><p>${named ? `Season ${n} of ` : ""}<em>${esc(siteName)}</em></p><p>Dermot R. Cochran</p><p><small>Updated ${longDate(updated)}. The story is still being written, and the newest copy is always at<br/>${esc(siteUrl)}</small></p><p><small>© Dermot R. Cochran. Free to read and to share unchanged, with credit, and not for sale: CC BY-NC-ND 4.0.</small></p></div>`)]);
  const episodes = new Map();
  for (const c of chapters) {
    if (!episodes.has(c.episode)) episodes.set(c.episode, []);
    episodes.get(c.episode).push(c);
  }
  const chapterDocs = chapters.map((c) => {
    const label = `Episode ${c.episode}${episodes.get(c.episode).length > 1 ? `, Chapter ${c.chapter}` : ""}`;
    const pic = c.image ? `<div class="pic"><img src="${esc(addImage(`images/chapters/${c.image}`))}" alt="${esc(c.imageAlt)}"/></div>` : "";
    return [c.id, page(c.title, `<p class="ep">${label}</p><h1>${esc(c.title)}</h1><p class="when">${esc(c.timestamp)}</p><p class="when">${esc(c.location)}</p>${pic}${chapterHtml(c.raw, { povs: c.povs, buildTier, addImage })}`)];
  });
  const backDocs = back && back.length ? [["back", page(BACK_TITLE, backHtml(back))]] : [];
  // An episode always shows its number: "Episode 4: Counted" when it has one chapter.
  const link = (c, label) => `<li><a href="${c.id}.xhtml">${label} ${esc(c.title)}</a></li>`;
  const toc = [...episodes].map(([e, list]) => list.length === 1
    ? link(list[0], `Episode ${e}:`)
    : `<li><span>Episode ${e}</span><ol>${list.map((c) => link(c, `${c.chapter}.`)).join("")}</ol></li>`).join("");
  const nav = page("Contents", `<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>${toc}${backDocs.length ? `<li><a href="back.xhtml">${BACK_TITLE}</a></li>` : ""}</ol></nav>`);
  const uid = `${siteUrl}#book`;
  const ncx = `<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="${esc(uid)}"/></head><docTitle><text>${esc(title)}</text></docTitle><navMap>${chapters.map((c, i) => `<navPoint id="n${i + 1}" playOrder="${i + 1}"><navLabel><text>${esc(c.title)}</text></navLabel><content src="${c.id}.xhtml"/></navPoint>`).join("")}${backDocs.length ? `<navPoint id="nback" playOrder="${chapters.length + 1}"><navLabel><text>${BACK_TITLE}</text></navLabel><content src="back.xhtml"/></navPoint>` : ""}</navMap></ncx>`;
  const type = (f) => (/\.png$/i.test(f) ? "image/png" : /\.webp$/i.test(f) ? "image/webp" : "image/jpeg");
  const all = [...docs, ...chapterDocs, ...backDocs];
  const opf = `<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id" xml:lang="en-IE"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">${esc(uid)}</dc:identifier><dc:title>${esc(listed)}</dc:title><dc:creator>Dermot R. Cochran</dc:creator><dc:language>en-IE</dc:language><dc:date>${updated}</dc:date><dc:rights>CC BY-NC-ND 4.0</dc:rights><meta property="dcterms:modified">${updated}T00:00:00Z</meta>${cover ? '<meta name="cover" content="cover-img"/>' : ""}</metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="book.css" media-type="text/css"/>${cover ? '<item id="cover-img" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>' : ""}${all.map(([id]) => `<item id="${id}" href="${id}.xhtml" media-type="application/xhtml+xml"/>`).join("")}${[...images.values()].map((f, i) => `<item id="pic${i + 1}" href="${esc(f)}" media-type="${type(f)}"/>`).join("")}</manifest><spine toc="ncx">${docs.map(([id]) => `<itemref idref="${id}"/>`).join("")}<itemref idref="nav"/>${[...chapterDocs, ...backDocs].map(([id]) => `<itemref idref="${id}"/>`).join("")}</spine></package>`;
  return zip([
    ["mimetype", "application/epub+zip"],
    ["META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'],
    ["OEBPS/content.opf", opf], ["OEBPS/nav.xhtml", nav], ["OEBPS/toc.ncx", ncx], ["OEBPS/book.css", CSS],
    ...(cover ? [["OEBPS/cover.jpg", cover]] : []),
    ...all.map(([id, html]) => [`OEBPS/${id}.xhtml`, html]),
    ...[...images].map(([file, name]) => [`OEBPS/${name}`, fs.readFileSync(path.join(srcDir, file))])
  ]);
}

// The date (YYYY-MM-DD) any of these chapter files last changed, from git, or
// the newest publication date where there is no history to ask.
function lastChanged(files, fallback) {
  try {
    const out = execFileSync("git", ["log", "-1", "--format=%cs", "--", ...files], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
    if (/^\d{4}-\d{2}-\d{2}$/.test(out)) return out;
  } catch { /* no git here */ }
  return fallback;
}

module.exports = { buildSeasonEpub, chapterHtml, lastChanged, longDate, zip, STILLS, TITLES };
