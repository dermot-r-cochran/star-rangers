const path = require("path");
const { platesFor, resolvePlates } = require("./lib/plates");
const { loreImageRel } = require("./lib/lore-image");
const { nestPlaces } = require("./lib/atlas");
const { VIDEOS } = require("./lib/videos");
const { mp4DurationSeconds, isoDuration } = require("./lib/mp4-info");
const { imageObject, videoObject, jsonLd } = require("./lib/media-structured-data");
const { chapterObject, seriesObject } = require("./lib/work-structured-data");
const { DateTime } = require("luxon");
const pluginNavigation = require("@11ty/eleventy-navigation");
const { createMarkdownRenderer, povTierVisible } = require("./lib/markdown-containers");
const { loadCharacterPages } = require("./lib/character-pages");
const { imageSize } = require("./lib/image-size");
const { isPlaceholderImage } = require("./lib/placeholder-marker");
const { seasonPortraits } = require("./lib/season-portraits");
const { chapterNeighbours, episodeNeighbours, seasonNeighbours } = require("./lib/episode-nav");
const { buildSeasonEpub, lastChanged, longDate } = require("./lib/season-epub");
const { seasonBack, backFile } = require("./lib/season-back");
const { readingMinutes, chapterPosition } = require("./lib/reading-time");
const { shortSetting } = require("./lib/short-setting");
const { followNeighbours } = require("./lib/follow-character");
const { characterImageRel, ownPortrait } = require("./lib/character-image");
const {
  getContentFilter,
  isCharacterIncluded,
  isChapterIncluded,
  isTopicPageIncluded,
  gatedThreadForPage,
  threadForPage,
  threadHasCarriedChapters,
  seasonChaptersStatus,
  getRelatedContentUrls
} = require("./lib/content-filter");
const { resolveRelatedTerm, resolvedRelatedTerms } = require("./lib/related-terms");
const {
  classifyContentPath,
  isRelatedTopicPageIncluded,
  isContentIncluded
} = require("./lib/classify-content");
const { threadForSeason, DEFAULT_REFERENCE_DOMAIN, STORYLINE_THREADS } = require("./lib/storyline-threads");
const { findMeanwhile, pickArchiveOption } = require("./lib/reading-options");
const { statusKey } = require("./lib/status-key");
const { byTitle, groupCharacters, groupLore, groupTimeline } = require("./lib/index-grouping");
const { findArchiveBacklinks } = require("./lib/archive-backlinks");
const { findLoreChapters } = require("./lib/lore-chapters");
const { findArchiveCompanions } = require("./lib/archive-companions");
const { getEdition, validateEditions, PRESENTATION_MODES, editionForDomain } = require("./lib/editions");
const { unlinkExcluded } = require("./lib/unlink-excluded");
const { viewpointChapters } = require("./lib/viewpoint-chapters");
const { planEpisodes } = require("./lib/plan-episodes");
const matter = require("gray-matter");
const fs = require("fs");

// classifyContentPath / isRelatedTopicPageIncluded / isContentIncluded moved
// verbatim to lib/classify-content.js (required above) so they can be
// unit-tested without booting Eleventy - the inputPath-not-layout hazard
// they guard against is documented there.

// Drives the eleventyComputed "ogImage" override below: maps a content
// type's own `image` front-matter field (already used by that layout's own
// <img> tag - see e.g. character.njk) to the same images/<dir>/ folder, so
// Open Graph/Twitter Card previews use the same picture as the page itself
// instead of requiring a second, separately-maintained field.
const OG_IMAGE_DIRS = {
  character: "characters",
  lore: "lore",
  codex: "codex",
  // "" = the value carries its own folder ("lore/x.jpg"): a glossary entry
  // usually borrows another page's picture (lib/content-schema.js).
  glossary: "",
  chapter: "chapters",
  journal: "journal"
};

// Site-wide fallback for any page with no page-specific image (chapters,
// listing pages, etc.) - returned outright rather than left for the
// template to fall back on, since Nunjucks' `default` filter only
// substitutes for `undefined`, not `null`, and would otherwise silently
// pass a null image straight through to the absoluteUrl filter.
const DEFAULT_OG_IMAGE = "/images/hero/home-launch.jpg";

// Describes the fallback hero itself, not the site - it is what a card
// actually shows whenever a page has no image of its own. Written from the
// file (the standing rule in story-bible/images.md), which is why it says
// the planet is *behind* the craft rather than the one being launched from:
// it is a distant crescent in the background, not the surface below.
const DEFAULT_OG_IMAGE_ALT =
  "An ascent javelin, a pale winged spaceplane, climbing steeply into a hazy morning sky on a long white exhaust trail, a distant coast and hills low along the bottom edge";

// `included` is threaded through explicitly (rather than relying on
// eleventyComputed's own dependency resolution already having swapped
// data.layout to "excluded.njk" by the time this runs) so an excluded
// page's real portrait/illustration can never leak into its Open Graph/
// Twitter Card preview, regardless of computed-field evaluation order. Keyed
// by classifyContentPath's inputPath-based `kind`, not data.layout, for the
// same reason isContentIncluded is - see that function's own comment.
// Journal entries carry no image of their own (all 38 at 8 October 2026),
// so every one of them fell back to the launch hero - which is how a chat
// app previewing "Almost Despaired" showed a space shuttle, a real
// twentieth-century vehicle, as the face of a 29th-century record (Dermot's
// Replika screenshot, 8 October 2026). The Journal has its own hero, the
// notebook the index shows, and that is what a journal card should carry.
// Since 2026-11-15 an entry may carry its own `image` (one of Dermot's own
// photographs, via OG_IMAGE_DIRS above), and the notebook is the fallback
// only for an entry without one.
const JOURNAL_OG_IMAGE = "/images/hero/journal-notebook.jpg";
const JOURNAL_OG_IMAGE_ALT =
  "An open journal on a wooden desk, headed Author's Journal in cursive above a dated handwritten entry, with an ink bottle behind it";

function computeOgImage(data, included) {
  if (!included) return DEFAULT_OG_IMAGE;
  const kind = classifyContentPath(data.page && data.page.inputPath);
  const dir = OG_IMAGE_DIRS[kind];
  // A lore page may borrow a chapter's, character's or glossary entry's
  // picture by naming that folder first (lib/lore-image.js).
  if (kind === "lore" && data.image) return `/images/${loreImageRel(data.image)}`;
  // A character page may show a borrowed picture, whose value carries its
  // own folder (lib/character-image.js, 2026-11-18).
  if (kind === "character" && data.image) return `/images/${characterImageRel(data.image)}`;
  if (dir && data.image) return `/images/${dir}/${data.image}`;
  // A timeline entry (since 2026-11-17) borrows the picture of what it
  // records from wherever that picture is filed, so its `image` carries its
  // own directory below src/images/ (src/_includes/timeline-image.njk).
  if (kind === "timeline" && data.image) return `/images/${String(data.image).replace(/^\/+/, "")}`;
  if (dir === "" && data.image) return `/images/${String(data.image).replace(/^\/+/, "")}`;
  return kind === "journal" ? JOURNAL_OG_IMAGE : DEFAULT_OG_IMAGE;
}

// Alt text for whatever computeOgImage settled on, so a card has a text
// alternative for the same reason the on-page <img> does. Follows the image
// itself rather than the page: once the fallback hero is in use, the page's
// own `image_alt` describes a file that is not in the card, and reusing it
// would caption the wrong picture - the failure mode the July 2026 audit
// found on-page and story-bible/images.md now has a standing rule against.
function computeOgImageAlt(data, ogImage) {
  if (ogImage === DEFAULT_OG_IMAGE) return DEFAULT_OG_IMAGE_ALT;
  if (ogImage === JOURNAL_OG_IMAGE) return JOURNAL_OG_IMAGE_ALT;
  return data.image_alt || data.title || undefined;
}

// The header image computeOgImage picks (never the site or Journal fallback,
// never a PENDING placeholder) and, on a character page, the gallery.
function computePageImages(data, included) {
  if (!included) return [];
  const own = computeOgImage(data, included);
  if (own === DEFAULT_OG_IMAGE || own === JOURNAL_OG_IMAGE) return [];
  const real = (src) => !isPlaceholderImage(path.join(__dirname, "src", src));
  const images = [];
  if (real(own)) images.push({ src: own, alt: data.image_alt || data.title });
  if (classifyContentPath(data.page && data.page.inputPath) === "character" && Array.isArray(data.gallery)) {
    for (const item of data.gallery) {
      if (!item || !item.image) continue;
      const src = `/images/characters/${data.id}/${item.image}`;
      if (real(src)) images.push({ src, alt: item.image_alt || data.title });
    }
  }
  return images;
}

// og:image:width / og:image:height, read from the file itself (lib/image-size.js).
// Worth the read: a platform that knows the dimensions can lay the card out
// before fetching the image. Returns undefined when the file can't be parsed,
// and base.njk then omits both tags - a guessed dimension is worse than none,
// since the platform reserves a box the image doesn't fill.
function computeOgImageSize(ogImage) {
  if (!ogImage) return undefined;
  const size = imageSize(path.join(__dirname, "src", ogImage));
  return size || undefined;
}

// Drives the eleventyComputed "ogType" override below: "article" for an
// actual content leaf, "website" for everything else (the homepage, and
// every listing/index page). Timeline entries stay "website" here, matching
// the pre-existing behavior - they use layout: base.njk directly, not a
// dedicated article layout.
const ARTICLE_KINDS = new Set(["character", "chapter", "lore", "codex", "glossary", "journal"]);

function computeOgType(data) {
  return ARTICLE_KINDS.has(classifyContentPath(data.page && data.page.inputPath)) ? "article" : "website";
}

// Filing key for a glossary term: its title with any leading article
// dropped, so "The Interval" sorts and files under I rather than T. Standard
// printed-glossary practice, and the reason it is worth the small oddity of
// a heading letter that doesn't match the first character on screen: a
// reader scanning for "Interval" looks under I.
//
// Deliberately NOT used for anything but presentation. `related:` terms
// resolve through glossaryUrl by exact title match (see CLAUDE.md on
// check-related-terms.js: matching is exact, leading articles included), so
// stripping an article here cannot affect which page a related link reaches.
const GLOSSARY_LEADING_ARTICLE = /^(?:the|a|an)\s+/i;

function glossaryAlphaKey(title) {
  return String(title || "").replace(GLOSSARY_LEADING_ARTICLE, "").trim();
}

// Drives the eleventyComputed "referenceDomain" override below: the bare
// domain the "Not included in this edition" placeholder (excluded.njk)
// links a reader to for a page THIS build excludes. Defaults to the
// full-site reference domain, which is a superset of every page ordinary
// CHARACTERS/TOPICS/THREADS narrowing excludes. A tier-gated thread is the
// exception - the reference domain sits at the general tier and excludes a
// contemplative thread too, so pointing there would just loop back to
// another placeholder; its pages point at the thread's own homeDomain
// instead, a domain at the thread's tier that actually carries it. Computed
// for every page but only ever read by excluded.njk, so its value on an
// included page is harmless.
function computeReferenceDomain(data) {
  const thread = gatedThreadForPage(data);
  return (thread && thread.homeDomain) || DEFAULT_REFERENCE_DOMAIN;
}

// Drives the eleventyComputed "giscusBoard" override below: the comments
// board THIS page's widget posts to. A page in a thread that names a
// `giscusProfile` (lib/storyline-threads.js - church-space, the Communion's
// board) uses that thread's board on whatever domain renders it; every other
// page uses the build's board (src/_data/giscus.js). Dermot's ruling,
// 2026-09-04: pick the board per page, so a shared chapter carries one
// conversation across every tier that shows it and the overlay keeps its
// own room. Membership comes from the same walk the tier gate uses. A
// scene-POV page carries its season on the pagination item rather than on
// its own front matter, so the probe reads either. On a fork the data file
// returns no thread boards at all and this is the build's board throughout.
function computeGiscusBoard(data) {
  const giscus = data.giscus;
  if (!giscus || !giscus.boards) return giscus;
  const season = data.season !== undefined ? data.season : data.item && data.item.season;
  const probe = { season, tags: data.tags, category: data.category, threadId: data.threadId };
  const thread = threadForPage(probe, (t) => Boolean(t.giscusProfile));
  return (thread && giscus.boards[thread.id]) || giscus;
}

module.exports = function(eleventyConfig) {
  const contentFilter = getContentFilter();
  // See getRelatedContentUrls's own comment: pulls in whatever lore,
  // timeline, and glossary pages the included characters' own bios link to,
  // on top of the existing tag/category matching below.
  contentFilter.relatedUrls = getRelatedContentUrls(contentFilter);

  // Mirrors the CHARACTERS/TOPICS pattern above: deploy.conf's THEME value
  // (see scripts/cpanel-deploy.sh) is exported to this Node process so
  // templates can vary copy per deployment target, not just swap CSS.
  // Falls back to "default" for any build that never sets THEME (local
  // dev, CI, GitHub Pages).
  eleventyConfig.addGlobalData("theme", String(process.env.THEME || "default").trim().toLowerCase());

  // Per-domain copy and flourishes (lib/editions.js). Separate from `theme`
  // above, which is now only a palette name again: `theme` was carrying both
  // jobs, and several domains share one palette, so it could not express a
  // per-domain tagline. Resolved from EDITION, falling back to THEME so the
  // untracked deploy.conf on every live clone keeps working unchanged - see
  // that file's MIGRATION SAFETY note before renaming any id.
  // Throws on a duplicate id or a missing theme file -
  // see validateEditions for why these need checking here
  // rather than by check-internal-links.js.
  validateEditions({
    audioDir: path.join(__dirname, "src", "audio"),
    cssDir: path.join(__dirname, "src", "css"),
    heroDir: path.join(__dirname, "src", "images", "hero")
  });
  eleventyConfig.addGlobalData("edition", getEdition());
  // The Plates page's selection for this edition (lib/plates.js): whether the
  // page and its nav link exist at all, and the resolved plates themselves.
  eleventyConfig.addGlobalData("platesListed", platesFor(getEdition().id).length > 0);
  // No selection, no page: an ignored template is never rendered, which a
  // `permalink: false` page still is (and base.njk cannot read a false url).
  if (!platesFor(getEdition().id).length) eleventyConfig.ignores.add("src/plates/**");
  eleventyConfig.addFilter("loreImageRel", loreImageRel);
  eleventyConfig.addFilter("nestPlaces", nestPlaces);
  // The Next link's setting cue, first place and year (lib/short-setting.js).
  eleventyConfig.addFilter("shortSetting", shortSetting);
  // The watch-page id of the clip a host page carries (lib/videos.js), or "".
  // A children's-tier short lore page leaves its body out, player included,
  // and keeps a link to the clip's watch page with this (Dermot, 25 November
  // 2026, the critic read of #2127 to #2131, as recommended).
  eleventyConfig.addFilter("watchClipFor", (url) => {
    const video = VIDEOS.find((v) => v.page === url);
    return video ? video.id : "";
  });
  eleventyConfig.addFilter("editionPlates", (editionId, lore, characters, codex) =>
    resolvePlates(platesFor(editionId), { lore, characters, codex }, (rel) =>
      isPlaceholderImage(path.join(__dirname, "src", "images", rel))
    )
  );
  // The <title> of a placeholder page follows the edition's own notice when
  // it carries one (src/_includes/excluded.njk renders the same string as
  // its heading), so the tab and the page agree on a plain-register domain.
  const excludedTitle = () => {
    const notice = getEdition().excludedNotice;
    return notice ? notice.title : "Not included in this edition";
  };

  // The presentation-mode registry, for the reader-side switcher in base.njk.
  // Exposed as data rather than hardcoded in the template so the control and
  // lib/editions.js cannot list different modes - the failure would be a button
  // that sets an attribute no CSS matches, which looks like nothing happening.
  // The id list is separate because the inline <head> script needs it as a JSON
  // array to validate a stored value against, and Nunjucks has no keys filter.
  eleventyConfig.addGlobalData("presentationModes", PRESENTATION_MODES);
  eleventyConfig.addGlobalData("presentationModeIds", Object.keys(PRESENTATION_MODES));

  // Same pattern as THEME above, but a plain on/off switch: lets a build
  // suppress the giscus comment widget entirely (see src/_includes/base.njk)
  // without touching the per-page comments/commentsCategory front matter
  // that decides which page *types* would otherwise carry it. Defaults on;
  // the GitHub Pages workflow sets COMMENTS_ENABLED=false because its
  // /star-rangers/-prefixed URLs would otherwise create a second, redundant
  // set of pathname-mapped discussions alongside the cPanel domains'.
  eleventyConfig.addGlobalData("commentsEnabled", String(process.env.COMMENTS_ENABLED || "true").trim().toLowerCase() !== "false");

  // Forker-facing override for the ~200 layout/content files that hardcode
  // "/star-rangers/" in absolute links (this project's own GitHub Pages
  // URL - see the NOTE in .cpanel.yml for why: Eleventy's own pathPrefix
  // stays "/" throughout this config, so every absolute href needs that
  // segment written out by hand for GitHub Pages' /star-rangers/
  // project-site subpath to resolve at all). Forking this repo under a
  // different name/host means setting SITE_PATH_PREFIX once instead of
  // hand-editing every file it appears in. Unset (local and CI builds)
  // leaves output byte-for-byte unchanged; the GitHub Pages workflow sets
  // it to "/" since 2026-10-06, when fianilchruinne.com became the Pages
  // custom domain and that build moved to the root; and cPanel builds don't
  // need it either - scripts/cpanel-deploy.sh already strips this same
  // Links to pages THIS build excludes are rendered as plain text, so no
  // reader reaches a "Not included in this edition" stub by clicking (Dermot's
  // choice, 2026-10-09, after a site review read the four such stubs reachable
  // from inside the canonical site as dead ends). The stub still builds at its
  // URL for a direct hit and now says what the page is (excluded.njk). The set
  // of excluded URLs is gathered by the `excludedPages` collection below;
  // collections resolve before any transform runs. Registered BEFORE the
  // SITE_PATH_PREFIX rewrite, which is why lib/unlink-excluded.js matches the
  // hardcoded /star-rangers/ form every href in the corpus is written in.
  // Since 2026-12-07 each URL maps to the domain that carries the page
  // (computeReferenceDomain, the same domain the placeholder names), and on
  // an edition whose placeholder may link off the domain (no excludedNotice)
  // the name stays a link to the page there instead of a dotted span - see
  // lib/unlink-excluded.js, A DOTTED NAME THAT GOES NOWHERE IS DROPPED.
  const excludedUrls = new Map();
  const offsiteLinks = !getEdition().excludedNotice;
  eleventyConfig.addCollection("excludedPages", (collectionApi) => {
    excludedUrls.clear();
    const pages = collectionApi.getAll().filter((item) => item.data.layout === "excluded.njk");
    for (const item of pages) if (item.url) excludedUrls.set(item.url, computeReferenceDomain(item.data));
    return pages;
  });
  eleventyConfig.addTransform("unlinkExcluded", function (content, outputPath) {
    if (outputPath && /\.html$/.test(outputPath)) return unlinkExcluded(content, excludedUrls, { offsite: offsiteLinks });
    return content;
  });

  // Watch pages (lib/videos.js, src/watch/): one per clip whose host page
  // this build carries, so a narrowed edition never gets a watch page for a
  // clip it hides. The set of ids feeds the transform below, which puts a
  // link to the watch page under the player on the host page, the one place
  // a reader (and a crawler) finds it from.
  const watchIds = new Set();
  eleventyConfig.addCollection("watchVideos", (collectionApi) => {
    watchIds.clear();
    const all = collectionApi.getAll();
    const out = [];
    for (const video of VIDEOS) {
      const host = all.find((item) => item.url === video.page);
      if (!host || host.data.layout === "excluded.njk") continue;
      if (!fs.existsSync(path.join(__dirname, "src", "video", `${video.id}-poster.jpg`))) continue;
      watchIds.add(video.id);
      // The page the film is an impression of, named only where this
      // edition carries it, so a narrowed build never points at a placeholder.
      const source = video.impressionOf && all.find((item) => item.url === video.impressionOf);
      const sourceCarried = source && source.data.layout !== "excluded.njk";
      out.push({
        ...video,
        impressionOf: sourceCarried ? video.impressionOf : undefined,
        impressionTitle: sourceCarried ? source.data.title : undefined,
        hostTitle: host.data.title,
        description: video.caption || host.data.description,
        // An English subtitle track where one sits beside the film
        // (<id>.en.vtt), found the same way as the poster so nothing is
        // registered twice. The watch page shows it on by default.
        subtitlesEn: fs.existsSync(path.join(__dirname, "src", "video", `${video.id}.en.vtt`)),
        duration: isoDuration(mp4DurationSeconds(path.join(__dirname, "src", "video", `${video.id}.mp4`)))
      });
    }
    return out;
  });
  eleventyConfig.addTransform("watchPageLinks", function (content, outputPath) {
    if (!outputPath || !/\.html$/.test(outputPath) || !content.includes("</video>")) return content;
    if (/[\\/]watch[\\/]/.test(outputPath)) return content;
    return content.replace(
      /<source src="\/star-rangers\/video\/([a-z0-9-]+)\.mp4"[^]*?<\/video>/g,
      (block, id) =>
        watchIds.has(id)
          ? `${block}\n<p class="video-watch-link"><a href="/star-rangers/watch/${id}/">Open the clip on its own page</a></p>`
          : block
    );
  });
  eleventyConfig.addFilter("chapterJsonLd", (data, pageUrl, siteUrl, workName) =>
    jsonLd(chapterObject({ ...data, pageUrl, siteUrl, workName }))
  );
  eleventyConfig.addFilter("seriesJsonLd", (siteUrl, workName, description) =>
    jsonLd(seriesObject({ siteUrl, workName, description }))
  );
  eleventyConfig.addFilter("imageJsonLd", (img, pageUrl, siteUrl, workName) =>
    jsonLd(imageObject({ src: img.src, alt: img.alt, pageUrl, siteUrl, workName }))
  );
  eleventyConfig.addFilter("videoJsonLd", (video, watchUrl, siteUrl, workName) =>
    jsonLd(videoObject({
      name: video.hostTitle, description: video.description, id: video.id,
      uploadDate: video.uploadDate, duration: video.duration,
      watchUrl, hostUrl: video.page, aboutUrl: video.impressionOf, siteUrl, workName
    }))
  );

  // prefix with its own post-build sed step, independently of this.
  const sitePathPrefix = process.env.SITE_PATH_PREFIX;
  if (sitePathPrefix && sitePathPrefix !== "/star-rangers/") {
    eleventyConfig.addTransform("rewriteSitePathPrefix", function (content, outputPath) {
      if (outputPath && /\.(html|css|js|xml|txt)$/.test(outputPath)) {
        // Only where /star-rangers/ is a ROOT-RELATIVE path - preceded by a
        // quote or an opening paren, which is how every href, src, srcset and
        // CSS url() begins. This was an unanchored split/join, and that is a
        // bug with a real precedent: the identical pattern in
        // scripts/cpanel-deploy.sh rewrote the substring inside an ABSOLUTE
        // url too, so the About page's link to
        // https://dermot-r-cochran.github.io/star-rangers/ was served as
        // https://dermot-r-cochran.github.io/ on every cPanel domain. The
        // character before /star-rangers/ in an absolute url belongs to the
        // host; anchoring on the delimiter is what tells the two apart.
        // `url=` is the one other delimiter a root-relative path follows: the
        // meta-refresh stubs in src/chapter-aliases.njk and src/version-latest.njk
        // write `content="0; url=/star-rangers/..."`, unquoted. On cPanel the
        // .htaccess RedirectMatch forwards the /star-rangers/ namespace anyway,
        // so the sed step never needed it; a root-served Pages build has no
        // .htaccess, and without this the stubs would land on a 404.
        return content.replace(/(["'(]|url=)\/star-rangers\//g, `$1${sitePathPrefix}`);
      }
      return content;
    });
  }

  // Wires up the :::pov / :::::scene custom containers used in chapter
  // content (see lib/markdown-containers.js) - without this, markdown-it
  // has no idea what those fences mean and renders them as literal text.
  // The renderer also gates tier-marked POV blocks (`::: pov <id>
  // tier=contemplative`) by this build's edition tier - see the TIER-GATED
  // section of lib/markdown-containers.js. scenePovPages.js builds its own
  // instance with the same option, so both views of a chapter agree.
  // Each POV header links its name to the character's page
  // (lib/character-pages.js), read once at config time.
  const characterPages = loadCharacterPages();
  eleventyConfig.setLibrary("md", createMarkdownRenderer({
    buildTier: getEdition().tier,
    characterUrl: (id) => (characterPages.get(String(id).toLowerCase()) || {}).url || null,
  }));

  // The chapter layout's "View from" buttons come from `povs:` front matter,
  // not from the rendered body, so they need the same gate: an entry carrying
  // `tier:` above this build's tier names a block the body no longer has.
  // A character page's Viewpoint chapters (lib/viewpoint-chapters.js).
  eleventyConfig.addFilter("viewpointChapters", (chapters, id, slug) =>
    viewpointChapters(chapters, [id, slug], (p) => povTierVisible(p.tier, getEdition().tier))
  );

  eleventyConfig.addFilter("povsForTier", (povs) =>
    (povs || []).filter((p) => povTierVisible(p && p.tier, getEdition().tier))
  );

  // The buttons show the rank and name only; the header keeps the full label.
  eleventyConfig.addFilter("povButtonName", require("./lib/pov-button-name").povButtonName);

  eleventyConfig.addPlugin(pluginNavigation);

  // Each asset directory carries a README.md for people (2026-09-06).
  // .eleventyignore keeps Eleventy from rendering them as pages, but
  // passthrough copy is a file copy and ignores that file, so the copy
  // itself has to leave them behind or every domain would serve /css/README.md.
  const notReadme = (filePath) => path.basename(filePath) !== "README.md";
  eleventyConfig.addPassthroughCopy({ "src/css": "css" }, { filter: notReadme });
  eleventyConfig.addPassthroughCopy({ "src/js": "js" }, { filter: notReadme });
  eleventyConfig.addPassthroughCopy({ "src/images": "images" }, { filter: notReadme });
  eleventyConfig.addPassthroughCopy({ "src/audio": "audio" }, { filter: notReadme });
  eleventyConfig.addPassthroughCopy({ "src/video": "video" }, { filter: notReadme });
  eleventyConfig.addPassthroughCopy({ "src/CNAME": "CNAME" });
  eleventyConfig.addPassthroughCopy({ "src/static/.htaccess": ".htaccess" });
  // /favicon.ico at the site root, in addition to the <link rel="icon"> tags in
  // base.njk. Browsers honour those tags; Google's favicon crawler, feed
  // readers, link-preview generators and bookmark managers request the
  // conventional root path first or as a fallback, and were getting a 404 -
  // which leaves a stale cached icon with nothing to be replaced by. Multi-size
  // ICO (16/32/48) embedding the same PNG bytes src/images/icons already ships.
  eleventyConfig.addPassthroughCopy({ "src/static/favicon.ico": "favicon.ico" });
  // robots.txt is no longer a static passthrough file - src/robots.njk
  // renders it so its Sitemap line can carry the right absolute domain
  // per deploy target (see src/_data/site.js and scripts/cpanel-deploy.sh).
  eleventyConfig.addPassthroughCopy({ "src/static/.well-known": ".well-known" });
  // The IndexNow key, served at the site root as <key>.txt so Bing and the
  // other IndexNow engines can confirm a submission came from this site. One
  // key serves every domain; scripts/indexnow.js finds it in _site/.
  eleventyConfig.addPassthroughCopy({ "src/static/indexnow": "/" });

  // Nunjucks' own built-in `slice` filter splits an array into N groups
  // (Jinja2's "columnize" behavior) rather than taking the first N items,
  // so the Atom feed (src/feed.njk) needs its own "first N" filter instead.
  eleventyConfig.addFilter("limit", (arr, n) => (arr || []).slice(0, n));

  eleventyConfig.addFilter("postDate", (dateObj) => {
    return DateTime.fromJSDate(dateObj, { zone: "utc" }).toFormat("LLLL d, yyyy");
  });

  eleventyConfig.addFilter("isoDate", (dateObj) => {
    return DateTime.fromJSDate(dateObj, { zone: "utc" }).toISODate();
  });

  eleventyConfig.addFilter("absoluteUrl", function(path, base = "https://dermot-r-cochran.github.io/star-rangers/") {
    if (!path) return base;
    if (/^https?:\/\//i.test(path)) return path;
    return new URL(path.replace(/^\/+/, ""), base).toString();
  });

  eleventyConfig.addFilter("zeroPad", (num) => String(num).padStart(2, "0"));

  // Reader-facing label for a season number. Season 0 is the prequel
  // Founding Era, presented by its thread name rather than as "Season 0"
  // (see lib/storyline-threads.js's `founding-era` thread, seasons: [0]);
  // every other season reads as "Season N". URLs, ids, and the
  // season/episode/chapter schema are unaffected - this is display only.
  eleventyConfig.addFilter("seasonLabel", (seasonNumber) =>
    Number(seasonNumber) === 0 ? "Founding Era" : `Season ${seasonNumber}`
  );

  // Groups a chapter/season under its storyline thread - see
  // lib/storyline-threads.js. Always returns a thread object (falling back
  // to the shared "Unsorted" placeholder), never null, so templates never
  // need their own default-handling for an unassigned season.
  eleventyConfig.addFilter("threadForSeason", (seasonNumber) => threadForSeason(seasonNumber));
  // The class key for a character's status badge: head clause, slugified -
  // see lib/status-key.js for why neither `lower` nor `slugify` was enough.
  eleventyConfig.addFilter("statusKey", (status) => statusKey(status));
  // Ordering and grouping for the Characters, Lore and Codex index pages -
  // see lib/index-grouping.js. Display only: the collections keep their order.
  eleventyConfig.addFilter("byTitle", (items) => byTitle(items));
  eleventyConfig.addFilter("groupCharacters", (items) => groupCharacters(items));
  eleventyConfig.addFilter("groupLore", (items) => groupLore(items));
  eleventyConfig.addFilter("groupTimeline", (items) => groupTimeline(items));

  // Distinct season numbers (sorted) that have at least one published
  // chapter in the given thread id. Templates use its length to decide
  // whether a thread's season-block titles are worth rendering: a thread
  // showing a single season just repeats its own heading in the block
  // title (most visibly the Founding Era, whose one season's label IS the
  // thread name), so they suppress the title when the length is 1.
  eleventyConfig.addFilter("seasonsInThread", (chapters, threadId) => {
    const seen = new Set();
    for (const chapter of chapters || []) {
      if (threadForSeason(chapter.data.season).id === threadId) {
        seen.add(Number(chapter.data.season));
      }
    }
    return [...seen].sort((a, b) => a - b);
  });

  // The letter a glossary term files under, for src/glossary/index.md's A-Z
  // jump bar and letter headings. Shares glossaryAlphaKey with the collection
  // sort above so the heading a term appears under is always the letter it
  // was sorted by.
  eleventyConfig.addFilter("glossaryAlphaLetter", (title) =>
    (glossaryAlphaKey(title).charAt(0) || "").toUpperCase()
  );

  // Kept for any caller that wants a URL no matter what: on a miss it still
  // falls back to the glossary index. The glossary layout no longer uses it
  // for Related Terms (2026-10-04) - see resolvedRelatedTerms below.
  eleventyConfig.addFilter("glossaryUrl", function(term, glossaryCollection, loreCollection) {
    const url = resolveRelatedTerm(term, glossaryCollection, loreCollection);
    return `/star-rangers${url || "/glossary/"}`;
  });

  // The `related:` terms that resolve ON THIS BUILD, each with its
  // prefixed url, so a layout links only pages the edition carries. On a
  // narrowed edition the collections are already filtered, so an excluded
  // page's term simply drops out of the list instead of linking to the
  // glossary index (the undercover-pets.com Smart Pet case, 2026-10-04).
  eleventyConfig.addFilter("resolvedRelatedTerms", function(related, glossaryCollection, loreCollection) {
    return resolvedRelatedTerms(related, glossaryCollection, loreCollection).map(({ term, url }) => ({
      term,
      url: `/star-rangers${url}`
    }));
  });

  // For the Atom feed (src/feed.njk) - formats a chapter's real-world
  // `date` (see lib/content-schema.js) as an RFC 3339 timestamp.
  eleventyConfig.addFilter("dateToRfc3339", (dateObj) => DateTime.fromJSDate(dateObj, { zone: "utc" }).toISO());

  // Groups the flat scenePovPages global data (src/_data/scenePovPages.js)
  // back into per-scene lists of characters for one chapter, so chapter.njk
  // can link out to each scene's individual per-character pages.
  eleventyConfig.addFilter("scenesForChapter", (pages, chapterId) => {
    const byScene = new Map();
    for (const p of pages || []) {
      if (p.chapterId !== chapterId) continue;
      if (!byScene.has(p.sceneNumber)) byScene.set(p.sceneNumber, []);
      byScene.get(p.sceneNumber).push(p);
    }
    return Array.from(byScene.entries())
      .sort((a, b) => Number(a[0]) - Number(b[0]) || a[0].localeCompare(b[0]))
      .map(([number, characters]) => ({ number, characters }));
  });

  // Drives chapter.njk's previousChapter/nextChapter pagination links - the
  // immediate neighbor in the already-sorted "chapters" collection (see
  // that collection's own definition below), which reads as one continuous
  // publication order across episode and season boundaries alike, the same
  // way a season/episode index's own chapter list already reads. Returns
  // null past either end, and naturally skips anything CHARACTERS/TOPICS/
  // THREADS filtering has excluded, since the collection itself already
  // omits those chapters - no dead links to hidden content.
  // The chapter layout's "In the Archive" block: every lore, glossary, codex
  // and journal page the build includes whose source cites this chapter (by
  // its URL or its /c/ alias) or names it in revealed_by / revised_by.
  // Derived, never authored; see lib/archive-backlinks.js. Scans the source
  // (rawInput) rather than rendered output so it is prefix-stable and does
  // not depend on render order.
  eleventyConfig.addFilter("archiveBacklinks", function(chapterData, lore, glossary, codex, journal) {
    const pages = [];
    const add = (items, section) => (items || []).forEach((item) => pages.push({
      title: item.data.title,
      url: item.url,
      section,
      raw: typeof item.rawInput === "string"
        ? item.rawInput
        : (item.template && item.template.frontMatter && item.template.frontMatter.content) || "",
      revealedBy: item.data.revealed_by,
      revisedBy: item.data.revised_by,
    }));
    add(lore, "lore"); add(glossary, "glossary"); add(codex, "codex"); add(journal, "journal");
    return findArchiveBacklinks(chapterData, pages);
  });

  // The lore layout's "In the chapters" block: the chapters this build
  // includes that reveal, revise, name, link to or are cited by this lore
  // page, in story order. The inverse of the two chapter-side blocks above
  // and below; derived, never authored. See lib/lore-chapters.js.
  const rawSource = (item) => typeof item.rawInput === "string"
    ? item.rawInput
    : (item.template && item.template.frontMatter && item.template.frontMatter.content) || "";
  eleventyConfig.addFilter("loreChapters", function(pageData, pageUrl, chapters, lore) {
    const loreItem = (lore || []).find((item) => item.url === pageUrl);
    const page = {
      title: pageData && pageData.title,
      url: pageUrl,
      raw: loreItem ? rawSource(loreItem) : "",
      revealedBy: pageData && pageData.revealed_by,
      revisedBy: pageData && pageData.revised_by,
    };
    const list = (chapters || []).map((item) => ({
      id: item.data.id,
      comment_id: item.data.comment_id,
      title: item.data.title,
      url: item.url,
      related: item.data.related,
      raw: rawSource(item),
    }));
    return findLoreChapters(page, list).map((entry) => ({ ...entry, url: `/star-rangers${entry.url}` }));
  });

  // The chapter layout's "From the Archive" aside: the Archive entries that
  // accompany this chapter - every glossary, lore or codex page the build
  // includes whose revealed_by names the chapter, plus those the chapter's
  // own `related:` names by title - each with its one-line account (short or
  // description; the plain line on a children's-tier build). Authored
  // anchors, derived rendering; see lib/archive-companions.js and the
  // 2026-10-05 ruling it realizes. Resolves against the build's own
  // collections, so a narrowed edition never shows an entry it excludes.
  eleventyConfig.addFilter("fromTheArchive", function(chapterData, related, glossary, lore, codex, tier) {
    const pages = [];
    const add = (items, section) => (items || []).forEach((item) => pages.push({
      title: item.data.title,
      url: item.url,
      section,
      category: item.data.category,
      short: item.data.short,
      description: item.data.description,
      plain: item.data.plain,
      titleChildren: item.data.title_children,
      plainChildren: item.data.plain_children,
      revealedBy: item.data.revealed_by,
    }));
    add(glossary, "glossary"); add(lore, "lore"); add(codex, "codex");
    return findArchiveCompanions(chapterData, related, pages, { tier }).map((entry) => ({
      ...entry,
      url: `/star-rangers${entry.url}`,
      groupedUnder: entry.groupedUnder ? `/star-rangers${entry.groupedUnder}` : undefined,
    }));
  });

  // "Other ways on": at the end of an episode, an episode of another thread
  // opening at the same moment, and one Archive entry, beside the Next link.
  // Derived, navigation only; see lib/reading-options.js.
  // The Reading Plan's first episodes (src/_includes/start-episodes.njk).
  eleventyConfig.addFilter("planEpisodes", (chapters, threadId) => planEpisodes(chapters, threadId, threadForSeason));
  eleventyConfig.addFilter("meanwhileIn", (chapters, id) => findMeanwhile(chapters, id, threadForSeason));
  eleventyConfig.addFilter("archiveOption", (companions) => pickArchiveOption(companions));

  // About how long a chapter takes to read (lib/reading-time.js), from its
  // own source file, read once per build. Takes a collection item.
  const readingMinutesCache = new Map();
  eleventyConfig.on("eleventy.before", () => readingMinutesCache.clear());
  eleventyConfig.addFilter("readingMinutes", (item) => {
    const inputPath = item && (item.inputPath || (item.page && item.page.inputPath));
    if (!inputPath) return 0;
    if (!readingMinutesCache.has(inputPath)) {
      let source = "";
      try { source = fs.readFileSync(inputPath, "utf8"); } catch (_) { source = ""; }
      readingMinutesCache.set(inputPath, readingMinutes(source));
    }
    return readingMinutesCache.get(inputPath);
  });
  // One character's previous and next viewpoint, for a scene-POV page
  // (lib/follow-character.js).
  eleventyConfig.addFilter("followNeighbours", (pages, item) => followNeighbours(pages, item));
  // A chapter's place in its own episode: { position, total }.
  eleventyConfig.addFilter("chapterPosition", (chapters, id) => chapterPosition(chapters, id));

  // An episode index page's way in and its neighbouring episodes
  // (src/_includes/episode-nav.njk; lib/episode-nav.js).
  eleventyConfig.addFilter("episodeNeighbours", (chapters, season, episode) => episodeNeighbours(chapters, season, episode));
  eleventyConfig.addFilter("seasonNeighbours", (chapters, season) => seasonNeighbours(chapters, season));

  // The season's chapters as one EPUB, offered on its page (lib/season-epub.js,
  // 2026-12-28). Made when the page is rendered, so the page can give its date
  // and size, and written after the build. Null unless SITE_BOOKS=1.
  const seasonBooks = new Map();
  eleventyConfig.on("eleventy.before", () => seasonBooks.clear());
  eleventyConfig.addFilter("seasonBook", (chapters, season, site) => {
    if (process.env.SITE_BOOKS !== "1") return null;
    const own = (chapters || []).filter((c) => Number(c.data.season) === Number(season));
    if (!own.length) return null;
    const code = `s${String(season).padStart(2, "0")}`;
    const updated = lastChanged(
      [...own.map((c) => c.inputPath), backFile(season)],
      own.map((c) => new Date(c.data.date).toISOString().slice(0, 10)).sort().pop()
    );
    const file = buildSeasonEpub({
      season, updated, back: seasonBack(season),
      siteName: site.name,
      siteUrl: `${String(site.canonicalBase || site.url).replace(/\/+$/, "")}/seasons/${code}/`,
      buildTier: getEdition().tier,
      chapters: own.map((c) => ({
        id: c.data.id, episode: Number(c.data.episode), chapter: Number(c.data.chapter),
        title: c.data.title, timestamp: c.data.timestamp, location: c.data.location,
        image: c.data.image, imageAlt: c.data.image_alt, povs: c.data.povs, raw: c.rawInput
      }))
    });
    const name = `fian-ilchruinne-${code}.epub`;
    seasonBooks.set(name, file);
    return { url: `/books/${name}`, updated, updatedText: longDate(updated), megabytes: Math.max(0.1, file.length / 1e6).toFixed(1) };
  });
  eleventyConfig.on("eleventy.after", ({ dir }) => {
    if (!seasonBooks.size) return;
    const out = path.join((dir && dir.output) || "_site", "books");
    fs.mkdirSync(out, { recursive: true });
    for (const [name, file] of seasonBooks) fs.writeFileSync(path.join(out, name), file);
  });

  // Inside the chapter's own cycle (lib/episode-nav.js).
  eleventyConfig.addFilter("previousChapterIn", (chapters, id) => chapterNeighbours(chapters, id).previous);
  eleventyConfig.addFilter("nextChapterIn", (chapters, id) => chapterNeighbours(chapters, id).next);

  // Same neighbor-lookup pattern as previousChapterIn/nextChapterIn, for
  // journal-entry.njk's own prev/next links - matched by url rather than a
  // dedicated id field, since journal entries don't have (or need) one.
  eleventyConfig.addFilter("previousJournalEntryIn", (entries, url) => {
    const index = (entries || []).findIndex((e) => e.url === url);
    return index > 0 ? entries[index - 1] : null;
  });
  eleventyConfig.addFilter("nextJournalEntryIn", (entries, url) => {
    const index = (entries || []).findIndex((e) => e.url === url);
    return index >= 0 && index < entries.length - 1 ? entries[index + 1] : null;
  });

  // Resolves a curated, ordered list of character ids (e.g. the home page
  // hero slideshow's per-theme cast) against the already content-filtered
  // "characters" collection - an id excluded by this deploy's own
  // CHARACTERS/TOPICS/THREADS narrowing (see lib/content-filter.js) simply
  // isn't in that collection and is silently skipped here, the same way a
  // typo'd id would be, rather than needing its own separate filtering pass.
  // Front matter can carry an absent, empty or whitespace-only value and all
  // three mean "no image"; only the first is falsy on its own.
  const isBlankValue = (v) => v === undefined || v === null || String(v).trim() === "";

  eleventyConfig.addFilter("charactersByIds", (characters, ids) =>
    (ids || [])
      .map((id) => (characters || []).find((c) => c.data.id === id))
      .filter(Boolean)
  );

  // Pages that actually have a picture. Kept separate from charactersByIds
  // rather than folded into it: that filter answers "which characters are
  // these ids", which a future caller may want for a list of names, and a
  // resolver that silently drops entries for a reason in its own name is the
  // kind of surprise that costs an afternoon.
  //
  // Added 2026-08-21 for the homepage hero. An edition's heroCharacterIds may
  // name a character with no `image:` - 24 of the 76 character pages have
  // none - and the slideshow rendered that as <img src=".../characters/">,
  // a request for the directory itself. Elvira is in the DEFAULT cast, so
  // every domain but undercover-pets.com was serving one broken slide of six
  // on the one page every reader lands on first. Silent, because a hero slide
  // is aria-hidden and decorative: nothing announces it and the crossfade
  // simply showed a gap where a portrait should be.
  //
  // Since 2026-08-29 a PLACEHOLDER-stamped portrait (a designed PORTRAIT
  // PENDING card - see scripts/mark-placeholder.js) is dropped the same way:
  // the front page shows finished portraits or nothing, on every domain. The
  // characters/ path here is the same one the slideshow template hardcodes
  // in src/index.md, which is the only caller of this filter.
  // The path below images/ of a character page's header picture: its own
  // portrait in characters/, or a borrowed picture that names its folder
  // (lib/character-image.js). character.njk is the only caller.
  eleventyConfig.addFilter("characterImage", (image) => characterImageRel(image) || "");

  eleventyConfig.addFilter("withImages", (pages) =>
    (pages || []).filter((p) =>
      p && p.data && ownPortrait(p.data.image) &&
      !isPlaceholderImage(path.join(__dirname, "src", "images", "characters", ownPortrait(p.data.image)))
    )
  );

  // The character portraits a season page shows (src/_includes/season-portraits.njk),
  // keyed on the character by `image_season` / a gallery item's `season` -
  // rules and the reason they are authored rather than derived in
  // lib/season-portraits.js. Takes `collections.characters`, so the strip
  // narrows with the edition like every other listing, and drops PLACEHOLDER
  // cards the way withImages does above.
  eleventyConfig.addFilter("seasonPortraits", (characters, seasonNumber) =>
    seasonPortraits(characters, seasonNumber, {
      isPlaceholder: (rel) => isPlaceholderImage(path.join(__dirname, "src", "images", "characters", rel))
    })
  );

  // Same resolve-by-id pattern as charactersByIds, but codex entries have no
  // `id` front-matter field (see lib/content-schema.js) - matched by
  // fileSlug instead, which is what a character's `known_codex` list stores.
  eleventyConfig.addFilter("codexByIds", (codexEntries, slugs) =>
    (slugs || [])
      .map((slug) => (codexEntries || []).find((c) => c.fileSlug === slug))
      .filter(Boolean)
  );

  // The current version of every page that is part of a version chain, for
  // src/version-latest.njk to build its /latest/ aliases from.
  //
  // A chain member declares `version_of` (the original's URL). The one with no
  // `superseded_by` is the current text. A page nobody has superseded is not in
  // a chain at all and gets no alias — its own URL is already current.
  //
  // This is a collection rather than a `pagination.before` filter in the
  // template's front matter, because that field has to be a real function and
  // YAML front matter cannot carry one — declaring it there silently filters
  // nothing, paginates the whole site, and every stub collides on one permalink.
  eleventyConfig.addCollection("versionChainCurrent", (collectionApi) =>
    collectionApi.getAll()
      .filter((item) => item.data.version_of && !item.data.superseded_by)
  );

  eleventyConfig.addCollection("characters", (collectionApi) =>
    collectionApi.getAll()
      .filter((item) => item.data.layout === "character.njk")
      .filter((item) => isCharacterIncluded(item.data, contentFilter))
  );

  eleventyConfig.addCollection("codex", (collectionApi) =>
    collectionApi.getAll()
      .filter((item) => item.data.layout === "codex.njk")
      .filter((item) => isTopicPageIncluded(item.data, contentFilter))
  );

  eleventyConfig.addCollection("lore", (collectionApi) =>
    collectionApi.getAll()
      .filter((item) => item.data.layout === "lore-entry.njk")
      .filter((item) => isRelatedTopicPageIncluded(item.data, contentFilter, item.url))
  );

  eleventyConfig.addCollection("chapters", (collectionApi) =>
    collectionApi
      .getAll()
      .filter((item) => item.data.layout === "chapter.njk")
      .filter((item) => isChapterIncluded(item.data, contentFilter))
      .sort((a, b) =>
        Number(a.data.season) - Number(b.data.season) ||
        Number(a.data.episode) - Number(b.data.episode) ||
        Number(a.data.chapter) - Number(b.data.chapter)
      )
  );

  // Every chapter, UNFILTERED - the one chapter collection that ignores
  // CHARACTERS/TOPICS/THREADS and the tier gate alike. Feeds the permanent
  // citation aliases in src/chapter-aliases.njk and nothing else.
  //
  // It has to be unfiltered so an external citation of /c/<comment_id>/ never
  // 404s on a narrowed clone. That is the same promise excluded.njk already
  // makes at a chapter's ordinary URL: the page still builds, as a placeholder
  // pointing at a domain that does have it. An alias that vanished on the
  // domains which narrow would break exactly the links this feature exists to
  // keep alive. It discloses nothing new either - the placeholder already sits
  // at the chapter's normal URL on every domain.
  //
  // Filtered by inputPath rather than by `layout`, because layout is rewritten
  // to "excluded.njk" for a hidden chapter (see the comment at the top of this
  // file); testing it here would silently drop precisely the chapters this
  // collection exists to cover.
  eleventyConfig.addCollection("allChapters", (collectionApi) =>
    collectionApi
      .getAll()
      .filter((item) => classifyContentPath(item.inputPath) === "chapter")
      .sort((a, b) =>
        Number(a.data.season) - Number(b.data.season) ||
        Number(a.data.episode) - Number(b.data.episode) ||
        Number(a.data.chapter) - Number(b.data.chapter)
      )
  );

  // Same "chapters" set, newest real-world `date` first rather than story
  // order - what the Atom feed (src/feed.njk) actually wants to announce.
  eleventyConfig.addCollection("recentChapters", (collectionApi) =>
    collectionApi
      .getAll()
      .filter((item) => item.data.layout === "chapter.njk")
      .filter((item) => isChapterIncluded(item.data, contentFilter))
      .sort((a, b) => b.date - a.date)
  );

  // Out-of-character author's notes (src/journal/). Since #271 (2 August
  // 2026) these ARE narrowed like the Codex on a filtered deploy - see
  // classifyContentPath's "journal" case in lib/classify-content.js - so
  // this collection lists every entry and the excluded ones render as
  // placeholders. Sorted oldest-first so journal-entry.njk's
  // previousChapterIn/nextChapterIn-style neighbor lookup reads in
  // publication order; journal/index.md reverses it for newest-first display.
  eleventyConfig.addCollection("journalEntries", (collectionApi) =>
    collectionApi
      .getAll()
      .filter((item) => item.data.layout === "journal-entry.njk")
      .sort((a, b) => a.date - b.date)
  );

  // Alphabetical by title, with leading articles ignored: "The Interval"
  // files under I, where a reader looks for it, rather than under T. Both
  // the order and the letter headings come from glossaryAlphaKey (see its
  // definition above) so they cannot disagree - which they did before this
  // sort existed, and visibly. src/glossary/index.md builds an A-Z jump bar
  // and a letter heading per group by walking this collection and emitting a
  // heading whenever the first letter changes from the previous entry. That
  // is correct for a sorted list and nonsense for an unsorted one: the
  // collection inherited getAll()'s own order, so letters alternated back
  // and forth (44 headings for 53 terms, 13 letters appearing more than
  // once) and the jump bar - which is deduplicated - anchored each letter to
  // its FIRST occurrence, leaving every later group unreachable from it.
  // Four of the five N terms could not be reached by clicking N.
  //
  // Only this page depends on the order; the other two consumers use
  // `| length` (src/llms.njk) and a title lookup (glossaryUrl), both
  // order-independent.
  eleventyConfig.addCollection("glossary", (collectionApi) =>
    collectionApi.getAll()
      .filter((item) => item.data.layout === "glossary-entry.njk")
      .filter((item) => isRelatedTopicPageIncluded(item.data, contentFilter, item.url))
      .sort((a, b) =>
        glossaryAlphaKey(a.data.title).localeCompare(
          glossaryAlphaKey(b.data.title), "en", { sensitivity: "base" }
        )
      )
  );

  eleventyConfig.addCollection("timelineEvents", (collectionApi) =>
    collectionApi
      .getAll()
      .filter((item) => item.inputPath.includes("/timeline/") && !item.inputPath.endsWith("/index.md"))
      .filter((item) => isRelatedTopicPageIncluded(item.data, contentFilter, item.url))
      .sort((a, b) => Number(a.data.sort_order) - Number(b.data.sort_order))
  );

  // Excluded content-leaf pages still build at their normal URL (so links
  // to them never 404) but render a placeholder instead of their real
  // content: swap the layout to one that doesn't emit `content`, and
  // replace the title so it doesn't leak into <title>/meta. Self-referencing
  // computed data (data.layout/data.title resolve to the original
  // frontmatter value here) is Eleventy's standard "draft" pattern; this is
  // a no-op whenever contentFilter.active is false.
  eleventyConfig.addGlobalData("eleventyComputed", {
    layout: (data) => (isContentIncluded(data, contentFilter) ? data.layout : "excluded.njk"),
    title: (data) => (isContentIncluded(data, contentFilter) ? data.title : excludedTitle()),
    // Falls back to `undefined` (not a placeholder string) so base.njk's
    // `{{ description | default(site.description) }}` renders the same
    // generic site description an ordinary description-less page already
    // gets, instead of announcing "there's hidden content here" via a
    // second placeholder string in the page's own meta tags.
    description: (data) => (isContentIncluded(data, contentFilter) ? data.description : undefined),
    ogImage: (data) => computeOgImage(data, isContentIncluded(data, contentFilter)),
    ogImageAlt: (data) =>
      computeOgImageAlt(data, computeOgImage(data, isContentIncluded(data, contentFilter))),
    ogImageSize: (data) =>
      computeOgImageSize(computeOgImage(data, isContentIncluded(data, contentFilter))),
    ogType: (data) => computeOgType(data),
    // The pictures a page shows as its own, for image search: read by the
    // image sitemap (src/sitemap.njk) and the ImageObject JSON-LD in base.njk.
    pageImages: (data) => computePageImages(data, isContentIncluded(data, contentFilter)),
    // Only read by excluded.njk (see computeReferenceDomain) - the domain a
    // reader is sent to for a page this build hides. A tier-gated thread's
    // excluded page points at its own homeDomain instead of the default
    // reference domain, so it never loops back to another placeholder.
    referenceDomain: (data) => computeReferenceDomain(data),
    // What the stub may say about the page it stands in for (excluded.njk,
    // since 2026-10-09): the page's own title and description, read back from
    // its file rather than from `data`, because the computed `title` and
    // `description` above have already been replaced by the time any other
    // computed field could read them. Only an excluded content file is read;
    // a paginated page has no file of its own and gets nothing. The edition
    // the reader is sent to is named by tier, so the sentence can say "the
    // contemplative edition" or "the full record" without a hand-kept table.
    excludedPage: (data) => {
      if (isContentIncluded(data, contentFilter)) return undefined;
      const inputPath = data.page && data.page.inputPath;
      let title, description;
      if (inputPath && /\.md$/.test(inputPath) && fs.existsSync(inputPath)) {
        try {
          const fm = matter(fs.readFileSync(inputPath, "utf8")).data || {};
          title = fm.title;
          description = fm.description;
        } catch (e) { /* a stub with nothing to say is still a stub */ }
      }
      const domain = computeReferenceDomain(data);
      const edition = editionForDomain(domain);
      return { title, description, domain, tier: edition ? edition.tier : null };
    },
    // The comments board this page posts to - see computeGiscusBoard. Read by
    // base.njk in place of the build-wide `giscus` global.
    giscusBoard: (data) => computeGiscusBoard(data),
    // A hidden page still returns HTTP 200 with a real placeholder body -
    // that IS the design, so no cross-link ever 404s - which means without
    // this a narrowed clone publishes up to a few hundred indexable "Not
    // included in this edition" pages. sitemap.xml already omits them (it
    // filters on layout != "excluded.njk"), but a crawler following the
    // internal links the placeholders exist to keep alive never consults a
    // sitemap. `follow` rather than `nofollow` deliberately: the one useful
    // thing on a placeholder is its link out to the reference domain, and
    // that should still be traversed. Emitted by base.njk only when set, so
    // an ordinary page gets no robots tag at all and any page may still opt
    // in via its own `robots` front matter. Driven off isContentIncluded
    // rather than data.layout for the reason documented at the top of this
    // file - by the time this evaluator runs, data.layout may already read
    // "excluded.njk" for an INCLUDED page's sibling and cannot be trusted.
    // A placeholder carries no Discussion widget: a comment box on a page the
    // build does not carry mounts another edition's board (Season 8 stubs on
    // a general-tier domain showed the contemplative board) and lets a
    // reader comment on a page they never saw. Weekly unit review, 12 Nov 2026.
    comments: (data) => (isContentIncluded(data, contentFilter) ? data.comments : false),
    robots: (data) => {
      if (!isContentIncluded(data, contentFilter)) return "noindex, follow";
      const t = emptyThreadLanding(data) || emptySeasonLanding(data);
      return t ? "noindex, follow" : data.robots;
    },
    // A thread landing page (src/threads/<id>/index.md) on an edition that
    // carries none of the thread's chapters: the domain that does, for the
    // page's one onward link (src/_includes/thread-empty.njk), or undefined.
    // Weekly unit review of starquest.site, 10 Dec 2026, his "All as recommended".
    emptyThread: (data) => emptyThreadLanding(data),
    // The same for a season or episode index page whose chapters this edition
    // leaves out (src/_includes/season-empty.njk). Weekly unit review of
    // young.fianilchruinne.com, 17 Dec 2026, his "Sounds good".
    emptySeason: (data) => emptySeasonLanding(data)
  });

  function emptySeasonLanding(data) {
    const m = /[\\/]seasons[\\/]s(\d+)[\\/](?:e(\d+)[\\/])?index\.md$/.exec((data.page && data.page.inputPath) || "");
    if (!m) return undefined;
    if (seasonChaptersStatus(m[1], m[2], contentFilter) !== "elsewhere") return undefined;
    const thread = threadForSeason(Number(m[1]));
    return {
      path: `/seasons/s${m[1]}/${m[2] ? `e${m[2]}/` : ""}`,
      domain: (thread.tier && thread.homeDomain) || DEFAULT_REFERENCE_DOMAIN
    };
  }

  function emptyThreadLanding(data) {
    const m = /[\\/]threads[\\/]([a-z0-9-]+)[\\/]index\.md$/.exec((data.page && data.page.inputPath) || "");
    if (!m) return undefined;
    if (threadHasCarriedChapters(m[1], contentFilter)) return undefined;
    const thread = STORYLINE_THREADS.find((t) => t.id === m[1]);
    if (!thread) return undefined;
    return { id: thread.id, domain: (thread.tier && thread.homeDomain) || DEFAULT_REFERENCE_DOMAIN };
  }

  return {
    dir: {
      input: "src",
      includes: "_includes",
      data: "_data",
      output: "_site"
    },
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk",
    dataTemplateEngine: "njk"
  };
};
