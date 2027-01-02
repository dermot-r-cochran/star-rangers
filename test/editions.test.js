// Pins lib/editions.js's readingPlan contract. The failure it guards is
// quiet: src/start/index.md resolves `startThreadId` against the build's own
// filtered chapters, so a plan naming a thread the edition excludes renders
// "Begin here" with nothing under it and the page merely looks unfinished.
// validateEditions refuses that at config time; these tests pin the rule
// with hand-built editions rather than the live registry, so a registry
// change can't make the guard vacuous.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("path");

const {
  DEFAULT_EDITION,
  allEditions,
  validateEditions,
  validateReadingPlan,
  validateSectionHeroes,
  validateStartHere
} = require("../lib/editions");

const REPO = path.join(__dirname, "..");
const HERO_DIR = path.join(REPO, "src", "images", "hero");

const goodPlan = () => ({
  startThreadId: "undercover-pets",
  intro: "Start here.",
  begin: "Press Next.",
  howToRead: "Read it straight through.",
  shelves: { characters: "Who everyone is." },
  more: "Other stories."
});

const edition = (overrides) => ({ ...DEFAULT_EDITION, id: "test", ...overrides });

test("the live registry validates, including every readingPlan and sectionHeroes it carries", () => {
  validateEditions({ audioDir: path.join(REPO, "src", "audio"), cssDir: path.join(REPO, "src", "css"), heroDir: HERO_DIR });
});

test("the default edition carries no readingPlan - Sen's note is the site-wide plan", () => {
  assert.equal(DEFAULT_EDITION.readingPlan, null);
});

test("startHere: null is fine, and church-space names its own thread", () => {
  validateStartHere(edition({ startHere: null }));
  const cs = allEditions().find((e) => e.id === "church-space");
  assert.equal(cs.startHere.threadId, "church-space");
  validateStartHere(cs);
});

test("startHere refuses an unknown thread, a thread the edition lacks, and an empty note", () => {
  const base = { threads: ["church-space"] };
  assert.throws(() => validateStartHere(edition({ ...base, startHere: { threadId: "no-such-thread", note: "x" } })), /not a registered thread/);
  assert.throws(() => validateStartHere(edition({ threads: ["undercover-pets"], startHere: { threadId: "church-space", note: "x" } })), /not in this edition's own threads/);
  assert.throws(() => validateStartHere(edition({ ...base, startHere: { threadId: "church-space", note: " " } })), /non-empty string/);
});

test("a null or absent readingPlan is fine", () => {
  validateReadingPlan(edition({ readingPlan: null }));
  validateReadingPlan(edition({}));
});

test("an edition that names its threads without the spine must carry a plan", () => {
  validateReadingPlan(edition({ threads: ["tissadelle-arc"], readingPlan: null }));
  assert.throws(
    () => validateReadingPlan(edition({ threads: ["orbital-five-o"], readingPlan: null })),
    /is required/
  );
});

test("an unfiltered edition may start on any registered thread", () => {
  validateReadingPlan(edition({ readingPlan: goodPlan() }));
});

test("a narrowed edition must name its start thread in its own threads", () => {
  validateReadingPlan(edition({ threads: ["undercover-pets"], readingPlan: goodPlan() }));
  assert.throws(
    () => validateReadingPlan(edition({ threads: ["orbital-five-o"], readingPlan: goodPlan() })),
    /not in this edition's own threads/
  );
  // Topic-only narrowing is still narrowing: a chapter is included by season
  // membership, and a topic tag can't stand in for that.
  assert.throws(
    () => validateReadingPlan(edition({ topics: ["undercover-pets.com"], readingPlan: goodPlan() })),
    /not in this edition's own threads/
  );
});

test("an unregistered start thread is refused", () => {
  assert.throws(
    () => validateReadingPlan(edition({ readingPlan: { ...goodPlan(), startThreadId: "no-such-thread" } })),
    /not a registered thread/
  );
});

test("every text field must be a non-empty string", () => {
  for (const field of ["intro", "begin", "howToRead", "more"]) {
    assert.throws(
      () => validateReadingPlan(edition({ readingPlan: { ...goodPlan(), [field]: "  " } })),
      new RegExp(`readingPlan\\.${field} must be a non-empty string`),
      field
    );
  }
});

test("shelves are keyed by the sections /start/ renders, nothing else", () => {
  assert.throws(
    () => validateReadingPlan(edition({ readingPlan: { ...goodPlan(), shelves: { journal: "x" } } })),
    /unknown section "journal"/
  );
  assert.throws(
    () => validateReadingPlan(edition({ readingPlan: { ...goodPlan(), shelves: ["x"] } })),
    /shelves must be an object/
  );
  assert.throws(
    () => validateReadingPlan(edition({ readingPlan: { ...goodPlan(), shelves: { lore: "" } } })),
    /shelves\.lore must be a non-empty string/
  );
});

test("the pets edition is the one that carries a plan today, and it starts on its own thread", () => {
  const pets = allEditions().find((e) => e.id === "pets");
  assert.ok(pets && pets.readingPlan, "pets edition has a readingPlan");
  assert.equal(pets.readingPlan.startThreadId, "undercover-pets");
  assert.ok(pets.threads.includes("undercover-pets"));
});

// ---- sectionHeroes -------------------------------------------------------

test("a null or absent sectionHeroes is fine", () => {
  validateSectionHeroes(edition({ sectionHeroes: null }), HERO_DIR);
  validateSectionHeroes(edition({}), HERO_DIR);
});

test("a section hero needs a known section, a bare filename and an alt", () => {
  const good = { characters: { image: "characters-hyrax.jpg", alt: "A hyrax on a machine." } };
  validateSectionHeroes(edition({ sectionHeroes: good }), HERO_DIR);
  assert.throws(
    () => validateSectionHeroes(edition({ sectionHeroes: { lore: good.characters } }), HERO_DIR),
    /unknown section "lore"/
  );
  assert.throws(
    () => validateSectionHeroes(edition({ sectionHeroes: { characters: { image: "hero/x.jpg", alt: "x" } } })),
    /bare filename/
  );
  assert.throws(
    () => validateSectionHeroes(edition({ sectionHeroes: { characters: { image: "characters-hyrax.jpg", alt: " " } } })),
    /alt must be a non-empty/
  );
});

test("a section hero must exist on disk and must not be the pending card", () => {
  assert.throws(
    () => validateSectionHeroes(edition({ sectionHeroes: { characters: { image: "no-such-file.jpg", alt: "x" } } }), HERO_DIR),
    /is not in/
  );
  // A PLACEHOLDER-stamped card is what the field exists to get past; naming
  // one as an override is refused. The site's own pending Characters card was
  // retired on 2026-10-11, so the stamped file is built in a temporary dir.
  const fs = require("fs");
  const os = require("os");
  const { MARKER } = require("../lib/placeholder-marker");
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "hero-"));
  try {
    const marker = Buffer.from(MARKER, "latin1");
    const len = Buffer.alloc(2);
    len.writeUInt16BE(marker.length + 2);
    const jpeg = Buffer.concat([Buffer.from([0xff, 0xd8, 0xff, 0xfe]), len, marker, Buffer.from([0xff, 0xd9])]);
    fs.writeFileSync(path.join(tmp, "stamped.jpg"), jpeg);
    assert.throws(
      () => validateSectionHeroes(edition({ sectionHeroes: { characters: { image: "stamped.jpg", alt: "x" } } }), tmp),
      /PLACEHOLDER-stamped/
    );
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});

test("the pets edition names a real, unstamped Characters hero", () => {
  const pets = allEditions().find((e) => e.id === "pets");
  assert.ok(pets.sectionHeroes && pets.sectionHeroes.characters);
  validateSectionHeroes({ ...DEFAULT_EDITION, ...pets }, HERO_DIR);
});

// ---- excludedNotice ------------------------------------------------------

const { validateExcludedNotice } = require("../lib/editions");

test("a null or absent excludedNotice is fine", () => {
  validateExcludedNotice(edition({ excludedNotice: null }));
  validateExcludedNotice(edition({}));
});

test("an excludedNotice needs title, intro and back, and nothing else", () => {
  const good = { title: "Not on this site", intro: "It isn't here.", back: "Back" };
  validateExcludedNotice(edition({ excludedNotice: good }));
  for (const field of ["title", "intro", "back"]) {
    assert.throws(
      () => validateExcludedNotice(edition({ excludedNotice: { ...good, [field]: " " } })),
      new RegExp(`excludedNotice\\.${field} must be a non-empty string`),
      field
    );
  }
  assert.throws(
    () => validateExcludedNotice(edition({ excludedNotice: { ...good, link: "https://x" } })),
    /unknown field "link"/
  );
});

test("the pets edition carries a plain-register notice", () => {
  const pets = allEditions().find((e) => e.id === "pets");
  assert.ok(pets.excludedNotice);
  validateExcludedNotice({ ...DEFAULT_EDITION, ...pets });
});

// THE TIER'S ABOUT PAGE (2026-09-14): a plain-register About a tier carries
// in place of the site-wide page, checked the way excludedNotice is.
const { validateAbout } = require("../lib/editions");

test("a null or absent about is fine", () => {
  validateAbout(edition({ about: null }));
  validateAbout(edition({}));
});

test("an about needs its two titles and two paragraph arrays, and nothing else", () => {
  const good = { title: "About", intro: ["Who made it."], grownUpsTitle: "For grown-ups", grownUps: ["How to reach him."] };
  validateAbout(edition({ about: good }));
  for (const field of ["title", "grownUpsTitle"]) {
    assert.throws(
      () => validateAbout(edition({ about: { ...good, [field]: " " } })),
      new RegExp(`about\\.${field} must be a non-empty string`),
      field
    );
  }
  for (const field of ["intro", "grownUps"]) {
    assert.throws(
      () => validateAbout(edition({ about: { ...good, [field]: [] } })),
      new RegExp(`about\\.${field} must be a non-empty array`),
      field
    );
    assert.throws(
      () => validateAbout(edition({ about: { ...good, [field]: ["ok", " "] } })),
      new RegExp(`about\\.${field}\\[1\\] must be a non-empty string`),
      field
    );
  }
  assert.throws(() => validateAbout(edition({ about: { ...good, email: "x" } })), /unknown field "email"/);
});

test("every children's-tier edition carries the tier's About, and no other tier does", () => {
  const children = allEditions().filter((e) => e.tier === "children");
  assert.ok(children.length >= 2, "two children's doors were registered by 2026-09-07");
  for (const e of children) {
    assert.strictEqual(e.about, TIERS.children.about, `${e.id} carries the tier's About, not a copy`);
    validateAbout({ ...DEFAULT_EDITION, ...e });
  }
  for (const e of allEditions().filter((e) => e.tier !== "children")) {
    assert.equal(e.about, undefined, `${e.id} serves the site-wide About`);
  }
});

// THE TIER LADDER (2026-09-03): children ⊂ young adult ⊂ general ⊂
// contemplative. The registry defines each tier once and spreads it; these pin
// that the chain nests, that every reading edition carries its tier whole, and
// what the ladder's predicate refuses.
const { TIER_ORDER, TIERS, editionFor } = require("../lib/editions");

const unionOf = (x) => new Set([...(x.threads || []), ...(x.characters || []), ...(x.topics || [])]);

test("the four tiers are in ascending order and each contains the one below", () => {
  assert.deepEqual(TIER_ORDER, ["children", "young-adult", "general", "contemplative"]);
  for (let i = 1; i < TIER_ORDER.length; i++) {
    const lower = unionOf(TIERS[TIER_ORDER[i - 1]]);
    const upper = unionOf(TIERS[TIER_ORDER[i]]);
    for (const v of lower) assert.ok(upper.has(v), `${TIER_ORDER[i]} lacks ${v}`);
    assert.ok(upper.size > lower.size, `${TIER_ORDER[i]} adds nothing over ${TIER_ORDER[i - 1]}`);
  }
});

test("the reading editions sit on their tiers and carry them whole", () => {
  const expect = { pets: "children", "the-told": "children", starquest: "young-adult", "young-star-rangers": "young-adult", sciencefiction: "general", fellowship: "contemplative", "church-space": "contemplative" };
  for (const [id, tier] of Object.entries(expect)) {
    const e = editionFor(id);
    assert.equal(e.tier, tier, id);
    const own = unionOf(e);
    for (const v of unionOf(TIERS[tier])) assert.ok(own.has(v), `${id} lacks ${v}`);
  }
  assert.ok(editionFor("starquest").threads.includes("undercover-pets"));
  assert.ok(["undercover-pets", "orbital-five-o"].every((t) => editionFor("sciencefiction").threads.includes(t)));
  assert.ok(
    ["undercover-pets", "orbital-five-o", "founding-era", "tissadelle-arc", "church-space"].every((t) =>
      editionFor("fellowship").threads.includes(t)
    )
  );
});

test("the canonical site is unfiltered and at the general tier; the codex site stands outside the ladder", () => {
  assert.equal(DEFAULT_EDITION.tier, "general");
  assert.equal(unionOf(DEFAULT_EDITION).size, 0);
  const archive = editionFor("fellowship-archive");
  assert.equal(archive.tier, "contemplative");
  assert.equal(archive.codexSite, true);
  assert.deepEqual(archive.threads, []);
});

test("an edition that narrows below its tier is what the ladder predicate refuses", () => {
  // validateEditions checks the live registry (which passes above); the rule
  // it applies is pinned here on a deliberately broken copy of an entry.
  const broken = { ...editionFor("starquest"), threads: ["orbital-five-o"] };
  const missing = [...unionOf(TIERS[broken.tier])].filter((v) => !unionOf(broken).has(v));
  assert.deepEqual(missing, ["undercover-pets"]);
});

test("a tier constant is a floor: young-star-rangers extends the young-adult tier and the general tier carries the extension", () => {
  const ysr = editionFor("young-star-rangers");
  const sq = editionFor("starquest");
  assert.ok(ysr.threads.includes("young-star-rangers"));
  assert.ok(!sq.threads.includes("young-star-rangers"), "starquest.site keeps the procedural's own page set");
  for (const t of sq.threads) assert.ok(ysr.threads.includes(t), `young-star-rangers lacks ${t}`);
  assert.ok(TIERS.general.threads.includes("young-star-rangers"), "the general tier must carry what any young-adult edition shows");
  assert.deepEqual(ysr.domains, ["young.fianilchruinne.com"]);
});

test("a tier constant is a floor: the-told extends the children's tier and the general tier carries the extension", () => {
  const btr = editionFor("the-told");
  const pets = editionFor("pets");
  assert.ok(btr.threads.includes("below-the-roof"));
  assert.ok(!pets.threads.includes("below-the-roof"), "undercover-pets.com keeps the agency's own page set");
  for (const t of pets.threads) assert.ok(btr.threads.includes(t), `the-told lacks ${t}`);
  assert.ok(TIERS.general.threads.includes("below-the-roof"), "the general tier must carry what any children's edition shows");
  assert.deepEqual(btr.domains, ["told.fianilchruinne.com"]);
  assert.equal(btr.presentation, "primer");
  assert.equal(btr.commentsEnabled, false);
});

test("quiet-houses is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-08 ("All as recommended" on the contemplative-season
  // outline): choice 2 (a), a new ungated thread; choice 17 (a), written at
  // the general rung and not carried by the children's or young-adult editions.
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "quiet-houses");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [18]);
  assert.ok(TIERS.general.threads.includes("quiet-houses"));
  assert.ok(TIERS.contemplative.threads.includes("quiet-houses"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("quiet-houses"));
  assert.ok(!TIERS.children.threads.includes("quiet-houses"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("quiet-houses"), `${id} keeps its own face`);
  }
});

test("far-edge is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-15 ("Yes, all eighteen" on the far-edge season
  // treatment): choice 2 (a), a new ungated thread registered with the first
  // chapter; choice 17 (a), written at the general rung and not carried by
  // the children's or young-adult editions.
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "far-edge");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [19]);
  assert.ok(TIERS.general.threads.includes("far-edge"));
  assert.ok(TIERS.contemplative.threads.includes("far-edge"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("far-edge"));
  assert.ok(!TIERS.children.threads.includes("far-edge"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("far-edge"), `${id} keeps its own face`);
  }
});

test("new-cotswolds is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-16 ("Yes, all twelve" on the New Cotswolds season
  // treatment): choice 2 (a), Season 20 registered with the first chapter;
  // the treatment's "Tier: general, ungated".
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "new-cotswolds");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [20]);
  assert.ok(TIERS.general.threads.includes("new-cotswolds"));
  assert.ok(TIERS.contemplative.threads.includes("new-cotswolds"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("new-cotswolds"));
  assert.ok(!TIERS.children.threads.includes("new-cotswolds"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("new-cotswolds"), `${id} keeps its own face`);
  }
});

test("dark-register is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-15 ("Yes to both, as recommended" on the first-contact
  // season treatment): choice 4 (a), registered with the first chapter;
  // choice 14 (a), the general rung, ungated. Season 21 by his "All as
  // recommended" of 2026-12-16.
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "dark-register");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [21]);
  assert.ok(TIERS.general.threads.includes("dark-register"));
  assert.ok(TIERS.contemplative.threads.includes("dark-register"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("dark-register"));
  assert.ok(!TIERS.children.threads.includes("dark-register"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("dark-register"), `${id} keeps its own face`);
  }
});

test("fifth-millennium is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-23 ("All as recommended" on the Fifth Millennium season
  // treatment): the thread is registered with the first chapter; choice 13
  // (a), Season 22; "Tier: general, ungated". The name and id are his of
  // 2026-12-11.
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "fifth-millennium");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [22]);
  assert.ok(TIERS.general.threads.includes("fifth-millennium"));
  assert.ok(TIERS.contemplative.threads.includes("fifth-millennium"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("fifth-millennium"));
  assert.ok(!TIERS.children.threads.includes("fifth-millennium"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("fifth-millennium"), `${id} keeps its own face`);
  }
});

test("hegemony-side is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-23 ("Yes, all as recommended" on the Cerebraun viewpoint
  // treatment): the regrading as a short season of its own, Season 23. The
  // thread of its own by his "Publish as recommended" of the same day
  // (story-bible/intake-2026-12-23-s23-the-humans-file.md, choice 2).
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "hegemony-side");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [23]);
  assert.ok(TIERS.general.threads.includes("hegemony-side"));
  assert.ok(TIERS.contemplative.threads.includes("hegemony-side"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("hegemony-side"));
  assert.ok(!TIERS.children.threads.includes("hegemony-side"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("hegemony-side"), `${id} keeps its own face`);
  }
});

test("venice is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-26 ("Yes, as recommended" on
  // story-bible/venice-season-treatment.md, choices 3 and 13).
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "venice");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [24]);
  assert.ok(TIERS.general.threads.includes("venice"));
  assert.ok(TIERS.contemplative.threads.includes("venice"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("venice"));
  assert.ok(!TIERS.children.threads.includes("venice"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("venice"), `${id} keeps its own face`);
  }
});

test("stand-one is an ungated general-tier thread: the general and contemplative tiers carry it, the rungs below do not", () => {
  // Dermot, 2026-12-30 ("All as recommended" on
  // story-bible/stand-one-season-treatment.md, choice 4).
  const { STORYLINE_THREADS } = require("../lib/storyline-threads");
  const thread = STORYLINE_THREADS.find((t) => t.id === "stand-one");
  assert.ok(thread, "the thread is registered");
  assert.equal(thread.tier, undefined, "church-space stays the only gated thread");
  assert.deepEqual(thread.seasons, [26]);
  assert.ok(TIERS.general.threads.includes("stand-one"));
  assert.ok(TIERS.contemplative.threads.includes("stand-one"), "the contemplative tier inherits it");
  assert.ok(!TIERS["young-adult"].threads.includes("stand-one"));
  assert.ok(!TIERS.children.threads.includes("stand-one"));
  for (const id of ["starquest", "young-star-rangers", "pets", "the-told"]) {
    assert.ok(!editionFor(id).threads.includes("stand-one"), `${id} keeps its own face`);
  }
});

test("five-islands is seated young-adult and listed on the general tier, so no young-adult face gains it by accident", () => {
  // Dermot, 2026-09-19 ("young adult, listed on the general tier") and
  // 2026-10-10 ("Approved"): Season 13 sits on the young-adult rung of
  // src/tiers/, with no edition of its own yet.
  assert.ok(TIERS.general.threads.includes("five-islands"), "the general tier carries the young-adult rung's threads");
  assert.ok(!TIERS["young-adult"].threads.includes("five-islands"), "the young-adult floor is starquest.site's page set");
  for (const id of ["starquest", "young-star-rangers"]) {
    assert.ok(!editionFor(id).threads.includes("five-islands"), `${id} keeps its own face`);
  }
});


test("aliasesOf inverts the ALIASES map: every parked alias of a domain, sorted, nothing for a domain nothing points at", () => {
  const { ALIASES, aliasesOf } = require("../lib/editions");
  assert.deepEqual(aliasesOf("starquest.site"), ["star-rangers.site", "starquest.online"]);
  assert.deepEqual(aliasesOf("https://www.fianilchruinne.com/"), [
    "fian-ilchruinne.com",
    "fian-ilchruinne.net",
    "fian-ilchruinne.online",
    "fian-ilchruinne.site",
    "fian-ilchruinne.space",
    "fianilchruinne.net",
    "fianilchruinne.online",
    "fianilchruinne.site",
    "fianilchruinne.space"
  ]);
  assert.deepEqual(aliasesOf("undercover-pets.com"), []);
  assert.deepEqual(aliasesOf(""), []);
  for (const alias of Object.keys(ALIASES)) {
    assert.ok(aliasesOf(ALIASES[alias]).includes(alias), `${alias} missing from aliasesOf(${ALIASES[alias]})`);
  }
});

test("sciencefiction.site ranks at fianilchruinne.com (Dermot, 2026-12-04) and every other edition outside the Fellowship ranks at itself", () => {
  const { editionForDomain } = require("../lib/editions");
  assert.equal(editionForDomain("sciencefiction.site").ranksAt, "fianilchruinne.com");
  assert.equal(editionForDomain("fianilchruinne.com").ranksAt || "", "");
  for (const host of ["church-space.site", "starquest.site", "undercover-pets.com"]) {
    assert.equal(editionForDomain(host).ranksAt || "", "", `${host} should rank at itself`);
  }
  assert.doesNotThrow(() => validateEditions({ audioDir: path.join(REPO, "src", "audio"), cssDir: path.join(REPO, "src", "css"), heroDir: HERO_DIR }));
});
