// Canonical registry of storyline threads and the season numbers each one
// covers - see story-bible/story-bible-summary.md's "Narrative Structure -
// Multiple Independent Storylines" section for the concept this formalizes.
//
// "Thread" here is strictly the MACRO concept: an independent storyline that
// groups whole seasons, with an id, a /threads/ landing page, and deploy-time
// filtering. The other thing the story bible once also called a "thread" -
// two or more parallel storylines running inside a SINGLE season and meeting at a
// convergence point - is now called a **strand** (Strand A / Strand B), and
// has no representation in this file or anywhere else in the engine. If you
// are looking for where strands are registered: nowhere. They are prose.
// See that section's "Terminology: thread vs. strand" table.
// Single source of truth, consumed both by the site's season/thread
// grouping (src/_data/storylineThreads.js re-exports STORYLINE_THREADS,
// .eleventy.js exposes threadForSeason as a template filter) and by
// deploy.conf's THREADS filter (lib/content-filter.js).
//
// `tier` (optional; one of lib/editions.js's TIER_ORDER) GATES a thread to a
// reading tier: every page belonging to it - its chapters (by season), any
// character/lore/codex/glossary/timeline entry tagged with its id, its own
// /threads/<id>/ landing page and its entry in the /threads/ listing - is
// hidden on every build whose edition sits BELOW that tier, including the
// unfiltered canonical site, GitHub Pages, local dev and any third-party
// fork (all of which resolve the default edition, at the general tier). On a
// build at or above the tier the thread is ordinary content, included unless
// a filter narrows it out. lib/content-filter.js applies the gate through
// lib/editions.js's tierVisible, the same predicate that gates a
// `::: pov <id> tier=...` block; the two cannot disagree.
//
// Declared here on the thread and nowhere else: there is no per-page `tier`
// front-matter flag for whole pages (a chapter's `povs:` entries carry one
// for individual blocks, which is a different thing), so a "gated page" is
// always a page that belongs to a gated thread - by season, by tag/category,
// or by an explicit `threadId` - never a page that declares itself gated.
//
// HISTORY. Until 2026-09-04 this was `private: true`: opt-in inclusion, the
// thread hidden everywhere unless a build NAMED it in CHARACTERS/TOPICS/
// THREADS, on the reasoning that church-space belonged to one pair of
// domains. The tier ladder of 2026-09-03 made the truer statement "it
// belongs to the contemplative tier", and Dermot ruled the same day-after
// that tier gating replace privacy. Every domain kept exactly the page set it
// had: the contemplative editions already named the thread in their filters,
// and the default edition sits at the general tier. What retired with the
// flag: the "excluded unless named in" case in the filter, and the validator's
// public-to-gated link boundary (a general-tier page linking into the thread
// now gets the ordinary excluded placeholder, like any other narrowed link).
// What stayed, re-purposed: `homeDomain` and `signatureTags` below.
//
// `homeDomain` (required on a gated thread; the registry test asserts it) is
// the bare domain where this thread's pages DO live - a domain at the
// thread's own tier. It exists so the "Not included in this edition"
// placeholder (src/_includes/excluded.njk) can point a reader at a domain
// that actually has the page. A gated thread's page is excluded on every
// build below its tier, the default full-site build included; without this
// the placeholder would send readers to fianilchruinne.com (the default
// reference domain), which sits at the general tier and excludes it too - a
// self-referential loop. With it, an excluded church-space page links to
// church-space.site instead. Ordinary excluded pages have no homeDomain and
// keep pointing at DEFAULT_REFERENCE_DOMAIN, the full-site superset that has
// them. (Deriving this from the tier's ranking host was considered and not
// done: the contemplative tier has two families, and the Communion's thread
// should send a reader to the Communion's door.)

// The bare domain of the full, unfiltered "reference" site - the superset a
// narrowed clone's excluded pages point back to. Every page below or at the
// general tier exists here, so it's the right target for anything excluded
// by ordinary CHARACTERS/TOPICS/THREADS narrowing; a thread gated above the
// general tier overrides it with its own homeDomain (see above), since this
// domain excludes it too.
const DEFAULT_REFERENCE_DOMAIN = "fianilchruinne.com";

// `cycle` (optional; absent means 1) names the cycle a thread belongs to
// (CLAUDE.md, "Thread vs. strand vs. arc"). Its one effect is on the way on:
// the previous and next links of a chapter, an episode page and a season page
// stay inside the cycle (lib/episode-nav.js), so no page of the first cycle
// leads into another time and a second-cycle page never leads back into it.
// Filtering, tiers and listings never read it. Dermot, 2026-12-23, choice 10
// of story-bible/intake-2026-12-23-s22e01.md.

const STORYLINE_THREADS = [
  {
    id: "founding-era",
    name: "Founding Era",
    description:
      "The years that made the Star Rangers both necessary and possible, under the last stretch of Military Space Command rule — before the Charter, and before Threshold Station's drift had a name.",
    seasons: [0]
  },
  {
    id: "tissadelle-arc",
    name: "Tissadelle Shepherd's Arc",
    description:
      "The chronological spine of the published series — Cadet to Principal to Line Captain to the Last Stand, and what the Last Stand leaves behind — carried across Seasons 1, 3, 5, 6, 7 and 15. Seasons 2 and 4 carry storylines that are not hers, Undercover Pets and Orbital Five-O, though she holds a viewpoint in each.",
    seasons: [1, 3, 5, 6, 7, 15]
  },
  {
    id: "undercover-pets",
    name: "Undercover Pets",
    // Plain register on purpose (2026-09-01, Dermot's direction): this line
    // is shown on /threads/ and in the Reading Plan on the children's domain,
    // and until then read at grade 14 beside chapters written at grade 7.
    description:
      "The Undercover Pets Detective Agency and the animals around it. Agent Barsik is a cat who reads the paperwork first. Bubochka is a rabbit still in training. And there is a small warm creature nobody can put a name to. Season 2, on Eden Space Habitat and the planet Drithane.",
    seasons: [2]
  },
  {
    id: "orbital-five-o",
    name: "Orbital Five-O",
    description:
      "The Governor's Investigative Task Force — Commander Kai Larsen closing the jurisdictional gap none of the five self-governing Compact habitats could close alone, answering to Governor Petra Voss directly and bypassing the Compact's slower consultative councils.",
    // Season 4 assigned 2026-08-05, Dermot's decision, hours after Season 2
    // was reassigned to undercover-pets: Seasons 2 and 4 were always the
    // slots reserved for storylines that don't run through Tissadelle, and
    // this fills the second of them. First chapter: S04E01C01.
    //
    // Season 10 registered 2026-09-04 with its first two chapters, at
    // Dermot's ruling of the same day that the thread's next season carries
    // an alien strand: two strands, the young Deputy at the wall and a
    // Chthonari crew, converging on two readings of one structure
    // (story-bible/five-o-second-season-treatment.md). Seasons within a
    // thread run chronologically: Season 4 sits at 2827, Season 10 at 2828.
    //
    // Season 17 registered 2026-12-07 with its first chapter, *Declared
    // Mass* (S17E01C01), at Dermot's "Yes, start the season" and "All as
    // recommended" of the same day: the thread's third season, one case at
    // 2830 (story-bible/five-o-third-season-treatment.md).
    seasons: [4, 10, 17]
  },
  {
    id: "young-star-rangers",
    name: "Young Star Rangers",
    description:
      "The Corps from the bottom rung — Cadets and Deputies in their first field postings, the Field Officers the Corps hands them to, and the first posting in which a raw Deputy learns what the rank most civilians mean by a Star Ranger actually does all day.",
    // Registered 2026-09-03 at Dermot's direction (story-bible/intake-2026-09-03.md,
    // sixth direction, readings confirmed the same day): the young-adult tier's
    // second thread, beside Orbital Five-O - cadets and Deputies inside the
    // Corps rather than a Governor's task force. Season 9 is its first
    // season; its first chapter, *Nothing to Report* (S09E01C01), was
    // drafted 2026-09-13 at Dermot's "Varn's arrival, draft it". The young
    // Deputy of the third direction is its protagonist - Iklix Varn, Zoe
    // Smith's - and 2826 - Shepherd's cadet year on Eden - is its guest window
    // (fourth direction).
    // Season 25, *Somebody to Come To*, is its second season, added 2026-12-27
    // with its first chapter, *Ready to Be Told* (S25E00C01): Dermot's "All as
    // recommended" on story-bible/young-star-rangers-second-season-treatment.md
    // and his "Publish it", the same day.
    seasons: [9, 25]
  },
  {
    id: "below-the-roof",
    name: "Below the Roof",
    description:
      "The Pandoids of Fliade from inside the deep networks — a people who keep their record by speaking it, met for the first time on their own ground rather than the survey's, written for the child reader.",
    // Registered 2026-09-06 at Dermot's ruling (story-bible/intake-2026-09-06.md,
    // third section: "Pandoid thread in child reader tier"). A children's-tier
    // thread with its own season; the first storyline carried by a non-human
    // ensemble. Season 11 is its first; a second was ruled 2026-09-08
    // ("Shadows - option 1 accepted": several Membrane Shadows near the
    // boundary feature, nothing solved -
    // story-bible/below-the-roof-second-season-treatment.md), numbered
    // Season 12 on 2026-10-03 in drafting order when its first chapter
    // S12E01C01 was drafted at Dermot's ask (the next free number; Five
    // Islands, planned for 12 in its treatment, takes the next free number
    // when its own first chapter exists). First chapter
    // S11E01C01 drafted and approved 2026-09-06 at Dermot's ask, ahead of the
    // endonym: every name in it is rendered in translation, and a Pandoid
    // section of story-bible/mind-design.md was written first. S11E01C02
    // (same day, at his ask "Endonym and naming") supplies both from inside:
    // the people are the Told, and a person's name is a telling - the first
    // true thing said of them that others went on repeating - rendered in
    // translation with hyphens; registered at src/glossary/the-told.md.
    // S11E01C03 (same day, at his ask): the manners argued for the first
    // time, how the up-people ask, and Stone-First keeping the margin where
    // it now is - on the line, in the open. S11E01C04 (2026-09-08, at his
    // ask, after ruling Strand A to five chapters): the waiting - the line
    // kept, the rising sound heard through the squeeze and not answered, a
    // small one the first to stand beside Stone-First. The convergence
    // (one act, two records) is C05, and the survey side is Strand B -
    // Episode 2, begun 2026-09-08 at his ask with S11E02C01 (Aravena and
    // Nakagawa; the eleven minutes and the relay from above; the question
    // asked of the dark, from inside). Episode 1 is the deep side entire,
    // Episode 2 the survey side entire, so a child who reads one episode
    // has one whole strand; the two convergence chapters close each.
    // S11E02C02 (same day, at his ask): the count kept, the boulders read
    // as the knock the party never gave, the adults wary of the moving
    // shadow (Dermot's ruling the same day: Pandoids are wary of shadows),
    // Egede's gift refused, and Aravena's third reading given - not today.
    // S11E01C05 and S11E02C03 (same day, at his ask, drafted as a pair):
    // the convergence, one act, two records - a stone set down on the line
    // by the smallest of the up-people, answered by a stone; neither side
    // records what was said. The season's two strands are complete: five
    // chapters below, three above. What either people does next is not
    // this season's.
    // "Below the Roof" was a working title taken from the Fliade entry - the
    // survey's own word, Pandoid, cannot name a thread told from inside. It
    // is the title now: ruled 2026-09-08, "Shape (b) agreed"
    // (story-bible/intake-2026-09-08.md, first section) - the door is The
    // Told, the thread is Below the Roof, and the ids differ on purpose.
    // Listed on GENERAL_TIER in lib/editions.js like young-star-rangers, so the
    // tiers above carry it and no narrowed face gains it by accident. Its own
    // children's edition, `the-told` on told.fianilchruinne.com (Dermot's
    // ruling, 2026-09-07: the door is named for the people), extends
    // `threads` from the children's floor; the thread keeps its working title.
    // A third season was ruled 2026-10-19 ("Recommendations accepted":
    // a telling heard - story-bible/below-the-roof-third-season-treatment.md),
    // numbered Season 14 in drafting order when its first chapter was drafted
    // at Dermot's ask the same day (Five Islands holds 13).
    // A fourth season was ruled 2026-11-27 (choice 9 of
    // story-bible/thread-completion-2026-11-27.md: "a fourth season, the
    // last shift", "told from both sides") and its treatment on 2026-11-28
    // ("Season 16 approved as recommended" -
    // story-bible/below-the-roof-fourth-season-treatment.md), numbered
    // Season 16, the next free number, when its first episode was drafted
    // the same day (Tissadelle's arc holds 15).
    seasons: [11, 12, 14, 16]
  },
  {
    id: "five-islands",
    name: "The Infinite Castle and the Timeless Library",
    description:
      "The Kingdom of the Five Islands from inside its own records — the court's chronicle recited under a tree, the Abbey's Accounting written in a hand that has never changed, and the Castle's people written in light — with a young keeper of each learning to hold one, and the survey's instruments at the edge of all three. Written for the young-adult reader.",
    // Registered 2026-10-03 at Dermot's ask "Draft the Five Islands first
    // chapter", on the treatment his 19 September rulings asked for
    // (story-bible/five-islands-treatment.md: the seat, the young-adult
    // tier, two or more strands, the two names). The id is the seat's
    // (a permalink, kept whatever the name becomes); the name is the
    // treatment's lean (a), the two names as given, confirmed by Dermot
    // the same day ("1a 2a 3a 4a-i 5a", story-bible/intake-2026-10-03.md,
    // last section), which also fixed the Castle: on Krilzat, the
    // founding ark's hull. Season 13 is the
    // next free number after Below the Roof took 12. Listed on GENERAL_TIER
    // in lib/editions.js on the young-star-rangers precedent (the lean in
    // open-questions.md), with no edition of its own yet - an edition is a
    // live-site decision and waits on him. Strand B, the Library, was
    // drafted first (S13E02C01) because it is the shortest reach from what
    // is published; Strand A, the Castle, is draftable since the ruling
    // above, so Episode 1 is empty only until its first chapter.
    seasons: [13]
  },
  {
    id: "quiet-houses",
    name: "The Quiet Houses",
    description:
      "The working houses that keep a quiet — people with a trade and a watch, a custom kept every morning, and a question nobody can settle for them. Its first season is at Teach na Faire, a Fellowship house that has kept a night vigil over one place for longer than the Survey Corps has kept its register.",
    // Registered 2026-12-08 with its first chapter, *The Night's Line*
    // (S18E01C01), as choice 2 (a) of story-bible/contemplative-season-treatment.md
    // asked ("registered with the first chapter"; Dermot's "All as
    // recommended" of the same day). NOT gated: it names no `tier`, on
    // purpose. His reading of the same day keeps church-space the only gated
    // thread, and this season is "a quiet register for every reader", with a
    // few `tier=contemplative` POV blocks in later episodes and none in the
    // first. Written at the general rung and listed on GENERAL_TIER in
    // lib/editions.js, so the general and contemplative editions carry it and
    // no children's or young-adult face gains it (choice 17 (a)).
    //
    // It must never carry church-space's tag or its signature tags
    // (communion-of-the-called, cnoc-na-mbeach, christianity): Cnoc na mBeach
    // and Brother Fintan may be named in its ungated prose, never linked or
    // tagged (choice 1 (a)). Season 18 is at 2836 UCSD, midsummer to
    // midwinter (choice 3 (a)). Whether a second season joins it is decided
    // after he has read this one (choice 16 (a)).
    seasons: [18]
  },
  {
    id: "far-edge",
    name: "The Far Edge",
    description:
      "The Knarr Line's far-edge run — out past the last of the Belt's worked claims to the body where the Tally are moored, and back — told from a hauler's common berth. Its first season opens in 2838 on the first night out of Knarrheim.",
    // Registered 2026-12-15 with its first chapter, *The Long One*
    // (S19E01C01), as choice 2 (a) of story-bible/far-edge-season-treatment.md
    // asked ("registered with the first chapter"; Dermot's "Yes, all
    // eighteen" of the same day). NOT gated: it names no `tier`, and
    // church-space stays the only gated thread. Written at the general rung
    // with no `tier=contemplative` block, and listed on GENERAL_TIER in
    // lib/editions.js, so the general and contemplative editions carry it
    // and no children's or young-adult face gains it (choice 17 (a)).
    //
    // The description says nothing past the first night out, on purpose:
    // the season's plan lives in the story bible, and a page may not name
    // a later episode's event as settled. Season 19 opens in 2838 UCSD
    // (choice 10 (a)). What follows it is decided after he has read it
    // (choice 18 (a)).
    seasons: [19]
  },
  {
    id: "new-cotswolds",
    name: "New Cotswolds",
    description:
      "A limestone farming country in another galaxy, past the end of the Archive's file on it, told from inside by the people who live there. Its first season, The Return Book, opens in 2826 with a waller laying a course of stone at first light, and follows the shelf's one Detective.",
    // Registered 2026-12-16 with its first chapter, *A Wall That Has Moved*
    // (S20E01C01), as choice 2 (a) of
    // story-bible/new-cotswolds-season-treatment.md asked ("registered with
    // the first chapter"; Dermot's "Yes, all twelve" of the same day;
    // story-bible/intake-2026-12-16-new-cotswolds-treatment.md). NOT gated:
    // it names no `tier`, and church-space stays the only gated thread.
    // Written at the general rung with no `tier=contemplative` block, and
    // listed on GENERAL_TIER in lib/editions.js, so the general and
    // contemplative editions carry it and no children's or young-adult face
    // gains it (the treatment: "Tier: general, ungated").
    //
    // The Archive holds nothing of this thread's present. Nobody in it has
    // a character page, and src/lore/new-cotswolds.md stays in the past
    // tense (his "A: Present, unseen", same day). The description names no
    // event past the first chapter's opening, on purpose: the season's plan
    // lives in the story bible. Season 20 runs 2826 to 2827 UCSD (choice
    // 3 (a)).
    seasons: [20]
  },
  {
    id: "dark-register",
    name: "The Dark Register",
    description:
      "A Survey Corps contact party at the far end of one drift route — four people on open rock, standing off from a stand of tall stems on a light world, with a hull in orbit and a route home certified as of a date. Its first season, The Measure, is told from the party's side, and opens in 2842 on the mapping pass's page for the world, read on the last morning aboard.",
    // Registered 2026-12-17 with its first chapter, *At Rest* (S21E01C01), as
    // choice 4 (a) of story-bible/first-contact-season-treatment.md asked
    // ("registered only with the first chapter"; Dermot's "Yes to both, as
    // recommended" of 2026-12-15). Season 21 by his "All as recommended" of
    // 2026-12-16, which gave Season 20 to new-cotswolds. NOT gated: it names
    // no `tier`, and church-space stays the only gated thread. Written at the
    // general rung with no `tier=contemplative` block, and listed on
    // GENERAL_TIER in lib/editions.js, so the general and contemplative
    // editions carry it and no children's or young-adult face gains it
    // (choice 14 (a)).
    //
    // The description names the party's side only, on purpose, and says
    // "told from the party's side" of the first season and not of the
    // thread: choice 6 (a) rules viewpoints for this season, and the
    // treatment leaves a later season room on either side. The people of
    // the stand are not yet met when the season opens (his ruling 5 (a) on
    // the design), their name is not on any page, and the two lore pages for
    // the world and its people stay held in the story bible until the
    // season's last chapter lands (choice 12 (a)). Nothing here names an
    // event past the first chapter's opening, and the thread's name is not
    // glossed. Season 21 is set in 2842 UCSD (choice 3 (a)).
    seasons: [21]
  },
  {
    id: "fifth-millennium",
    name: "The Fifth Millennium",
    description:
      "Another time, 4275 UCSD, more than fourteen centuries after the present of every other thread — a survey party on the cold plains of a dry world whose seas lie on the floors of deep basins, and the carriers of the people who live below, met at a ledge in the cloud. Its first season, A Half Abroad, opens in the wet season, on a carrier who watches a visitor stop on the stair.",
    // Registered 2026-12-23 with its first chapter, *Stops* (S22E01C01), as
    // story-bible/fifth-millennium-season-treatment.md rules ("The thread
    // is registered with the first chapter"; choice 13 (a), Season 22, A
    // Half Abroad; Dermot's "All as recommended" of 2026-12-23). The name
    // and id are his of 2026-12-11 ("The Fifth Millennium"). It is the
    // second cycle's thread (CLAUDE.md, "Thread vs. strand vs. arc"): a
    // cycle has no id and no engine consequence, so this is an ordinary
    // thread entry. NOT gated: it names no `tier`, and church-space stays
    // the only gated thread. Written at the general rung with no
    // `tier=contemplative` block, and listed on GENERAL_TIER in
    // lib/editions.js, so the general and contemplative editions carry it
    // and no children's or young-adult face gains it (the treatment's
    // "Tier: general, ungated").
    //
    // The description is where a reader is told that this is another time,
    // since no first-cycle page may know of this cycle. It says nothing
    // past the first chapter: it names no person, does not name the people
    // or their world, explains no custom of theirs, and says nothing of how
    // long anyone lives or of the party's home. No lore, glossary or
    // character page exists for anything in the season (the treatment's
    // "Pages: none"), and the chapters carry no `related:` list and link
    // no Archive page, so no first-cycle page gains a backlink to them.
    seasons: [22],
    cycle: 2
  },
  {
    id: "hegemony-side",
    name: "The Hegemony's Side",
    description:
      "The record's present as the Cerebraun Hegemony's own officers meet it, told from inside nine centres and two channels. Its first season, The Humans File, is set at Halyx Relay Station in the late summer of 2829: a classifier of the survey service is posted there to finish the standing reading on humans, which has a first part that ends about three centuries back, and nothing under it.",
    // Registered 2026-12-23 with Season 23, *The Humans File* (S23E01C01-C04),
    // published at his "Publish as recommended" of 2026-12-23. His ruling of 2026-12-23, "Yes, all as recommended",
    // on story-bible/cerebraun-viewpoint-treatment.md: the regrading, as a
    // short season of its own (one episode of four chapters), viewpoints the
    // classifier and Sohrel, no human viewpoint. Season 23 because Season 22
    // is taken by *A Half Abroad*, ruled the same day.
    //
    // The THREAD is ruled by the same word ("Publish as recommended", choice 2
    // of story-bible/intake-2026-12-23-s23-the-humans-file.md): a thread of
    // its own rather than a late season of tissadelle-arc, which was ruled
    // complete on 2026-11-27 and has no Shepherd in these chapters.
    // NOT gated: it names no `tier`, and church-space stays the only gated
    // thread. Written at the general rung and listed on GENERAL_TIER in
    // lib/editions.js, so no children's or young-adult face gains it (his
    // ruling of the same day keeps the Cerebraun off the children's page
    // until this story is written).
    seasons: [23]
  },
  {
    id: "venice",
    name: "Venice",
    description:
      "The floating city from inside its houses, with the people who keep them in repair. Its first season, The Second Showing, opens in the early autumn of 2826 with Flavia Zennaro, who is quick and good at the work, and a kitchen door that drags on its floor.",
    // Registered 2026-12-26 with its first chapter, *The Stair Door*
    // (S24E01C01). Dermot's "Yes, as recommended" of that day, on
    // story-bible/venice-season-treatment.md: choice 3 (a), a new thread
    // named for its place; choice 13 (a), Season 24, *The Second Showing*,
    // general and ungated. Published at his "Yes, publish it", the same day.
    // NOT gated: it names no `tier`, and church-space stays the only gated
    // thread. Listed on GENERAL_TIER in lib/editions.js.
    seasons: [24]
  },
  {
    id: "stand-one",
    name: "Stand One",
    description:
      "A wood of oak under a roof on Mars, and the few people who answer for it. Its first season, There Were to Be Others, opens in October 2826 with the walk they take once in every Martian year, and with bare crowns at the far end.",
    // Registered 2027-01-02 with its first chapter, *Walked, Lock to End*
    // (S26E01C01). Dermot's "All as recommended" of 2026-12-30, on
    // story-bible/stand-one-season-treatment.md: choice 4 (a), a new thread
    // named for its place, Season 26, *There Were to Be Others*, general and
    // ungated. Published at his "Publish as recommended", 2027-01-02.
    // NOT gated: it names no `tier`, and church-space stays the only gated
    // thread. Listed on GENERAL_TIER in lib/editions.js.
    seasons: [26]
  },
  {
    id: "church-space",
    name: "Church Space",
    // NOT a parallel storyline in the ordinary sense, despite living in a
    // registry of them - this description was corrected 2026-07-25 to match
    // the author's intent. Since 2026-08-05 the thread does carry chapters
    // (Season 8), but they are overlay narrative - devotional reading kept
    // beside the shared record - alongside the lore, codex entries, a
    // character, a journal entry, and the thread's own landing page and FAQ.
    //
    // That list is a shape, not an inventory - it went stale once already by
    // being read as one (the journal entry was missing from it until
    // 2026-07-29). Don't maintain a count here. The authoritative answer is
    // always the corpus itself: every page in this thread carries the
    // "church-space" tag, except the two pages under src/threads/church-space/,
    // which acquire it from their `threadId` instead (see gatedThreadForPage
    // in lib/content-filter.js). So `grep -rl church-space src` is the query,
    // and the only durable claim worth making in a comment is the one below -
    // that no chapters are among them.
    //
    // It is an OVERLAY: an optional
    // devotional reading of the same reality every other domain shows,
    // concentrated on the spiritual layer, carried by the contemplative
    // tier. It rides the thread registry because tag-based membership plus
    // a `tier` gate is exactly the machinery an overlay needs - not because
    // it is a storyline. See story-bible-summary.md's canon-status table
    // ("Overlay") for the status it carries: not canon, and not codex either.
    description:
      "An optional overlay for the contemplative reading tier — fellowshipoflight.org and church-space.site: commentary reading the same reality through an explicitly Christian and evangelical lens, concentrated on the spiritual layer. Not part of the main published canon, and not a separate storyline — the events are the same events. Its season is also on the main site.",
    // Season 8 assigned 2026-08-05 with the thread's first chapter
    // (S08E01C01, The Night Office), under Dermot's same-session direction
    // to create additional seasons as needed. The overlay reading of the
    // note above still governs: church-space chapters are devotional
    // narrative beside the shared record, never load-bearing for it, and
    // they carry no canon_facts. Season membership is also what hides them:
    // threadForSeason(8) -> this thread -> tier gate, so an S8 chapter is
    // excluded on every build that doesn't opt in, with no per-page tagging
    // needed (the s08 season/episode index pages use `threadId` for the
    // same effect, since index pages carry no season front matter).
    seasons: [8],
    // Gated to the contemplative tier (Dermot's ruling, 2026-09-04; `private:
    // true` until then - see the HISTORY note above). Visible on
    // fellowshipoflight.org, fellowshipoflight.site and church-space.site,
    // whose editions sit at that tier; absent on every build below it.
    tier: "contemplative",
    // THE SEASON IS OPEN ON THE MAIN SITE (Dermot, 28 December 2026, "Open
    // Season 8"): the thread's chapters and their season and episode index
    // pages show on an unfiltered build at this tier or above, which is
    // fianilchruinne.com. The gate above still holds the rest of the thread,
    // and every tier-marked block inside the chapters. A narrowed edition
    // below `tier` gains nothing. Read by isTierExcluded and isThreadListed
    // in lib/content-filter.js.
    openSeasonsTier: "general",
    // Where church-space pages actually live - a domain at the thread's own
    // tier. See DEFAULT_REFERENCE_DOMAIN / `homeDomain` comments above:
    // excluded.njk links here rather than to fianilchruinne.com, which sits
    // at the general tier and excludes this thread too.
    homeDomain: "church-space.site",
    // THE BOARD FOLLOWS THE THREAD, NOT THE DOMAIN (Dermot's ruling,
    // 2026-09-04, story-bible/intake-2026-09-04.md, seventh message: "pick
    // the board per page"). Every page in this thread carries its comment
    // widget on the Communion's own board (the `church-space` profile in
    // src/_data/giscus.js), on whichever domain renders it; every other page
    // on the same domain uses the build's board, which for the contemplative
    // editions is now the shared pool. Until this ruling the board was chosen
    // per BUILD (`giscusProfile` on the edition), which was fine while the
    // contemplative editions carried only this thread and became a split
    // conversation the day the tier ladder (2026-09-03) gave them the whole
    // main sequence: a Season 1 chapter on fellowshipoflight.org showed a
    // second, empty thread on the Communion board instead of the one the same
    // chapter carries everywhere else. The Communion board held no discussion
    // at all when the switch was made (measured the same day), so nothing was
    // orphaned. Resolved by .eleventy.js's `giscusBoard`, through
    // threadForPage in lib/content-filter.js - the same membership signals
    // the tier gate reads.
    giscusProfile: "church-space",
    // Hand-curated tags that, in practice, only ever appear on pages that
    // also carry the "church-space" tag itself - used by
    // scripts/validate-content.js's checkGatedThreadSignatureTags to catch
    // the failure mode the tier gate can't catch on its own: a new
    // lore/character/codex page written for this thread that forgets the
    // "church-space" tag, and so silently ships on every general-tier
    // domain instead of staying above the gate (isTierExcluded has nothing
    // to match on without the tag).
    //
    // Deliberately hand-curated, NOT auto-derived from "tags that happen to
    // co-occur with church-space today" - a concept like "kieme" is shared
    // cosmology (also tagged on public pages like cosmic-cascade.md), so
    // auto-derivation would false-positive on it. Add a tag here only when
    // introducing a new church-space-exclusive institution/concept/character
    // slug (e.g. a new hermitage, a new Communion office) that has no
    // legitimate reason to appear untagged on a public page.
    signatureTags: ["communion-of-the-called", "cnoc-na-mbeach", "christianity"]
  }
];

// A season whose number isn't claimed by any registered thread yet (e.g. a
// freshly published Season 2/4 before someone assigns it) falls back to
// this rather than disappearing from groupings or crashing template code.
const UNSORTED_THREAD = {
  id: "unsorted",
  name: "Unsorted",
  description: "Seasons published before being assigned to a storyline thread."
};

function threadForSeason(seasonNumber) {
  const n = Number(seasonNumber);
  return STORYLINE_THREADS.find((thread) => thread.seasons.includes(n)) || UNSORTED_THREAD;
}

// The cycle a season belongs to: its thread's `cycle`, or the first.
function cycleForSeason(seasonNumber) {
  return threadForSeason(seasonNumber).cycle || 1;
}

module.exports = { STORYLINE_THREADS, UNSORTED_THREAD, DEFAULT_REFERENCE_DOMAIN, threadForSeason, cycleForSeason };
