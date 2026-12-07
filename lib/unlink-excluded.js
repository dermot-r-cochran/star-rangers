"use strict";

// Un-link anchors that point at pages THIS build excludes.
//
// A narrowed edition, and the general tier under the thread gate, still
// build every page at its normal URL: an excluded page renders the
// "Not included in this edition" placeholder (src/_includes/excluded.njk) so
// no link ever 404s. Until 2026-10-09 the links themselves stayed live, so a
// reader clicking a name on Brother Fintan's page arrived at a stub that sent
// them to another domain with no idea what they had been about to read. A
// site review that day read the four such stubs reachable from inside the
// canonical site as dead ends, and Dermot chose this: the stub stays for a
// direct hit (and says what the page is - see excluded.njk), but no reader
// reaches it by clicking, because a link to an excluded page is rendered as
// plain text.
//
// Pure function so test/unlink-excluded.test.js can pin it without booting
// Eleventy. The set of excluded URLs is gathered by a collection in
// .eleventy.js (collections resolve before transforms run) and handed in.
//
// What counts as a link to an excluded page: an <a> whose href is a
// root-relative /star-rangers/ URL (the only form the corpus writes - see the
// SITE_PATH_PREFIX transform, which runs AFTER this one for the same reason)
// whose path, with any fragment or query stripped and a trailing slash
// ensured, is in the set. The anchor's inner HTML is kept verbatim inside a
// <span class="gated-link"> that carries the original path in a data
// attribute, so a stylesheet can mark it and a curious reader can still see
// where the page lives. Nothing else in the content is touched.

const ANCHOR = /<a\b([^>]*)\bhref="(\/star-rangers\/[^"]*)"([^>]*)>([\s\S]*?)<\/a>/g;

function normalisePath(href) {
  let p = String(href).split("#")[0].split("?")[0];
  if (!p.endsWith("/")) p += "/";
  return p;
}

// A DOTTED NAME THAT GOES NOWHERE IS DROPPED (Dermot, 7 December 2026,
// verbatim "There is almost no point showing the dotted line link that goes
// nowhere - unless it offers an optional link to the main site"). Until then
// the span above was marked by a dotted underline and a "Not carried by this
// edition" hint, which told a reader only that they could not go on. Now:
//
//   - where the edition may send a reader to another domain, and the caller
//     knows which domain carries the page (a Map of URL -> domain: the full
//     record, or a tier-gated thread's own home), the name stays a real link
//     to that page there, marked `offsite-link` and titled with the domain,
//     so following it is the reader's choice and never a surprise;
//   - otherwise (the children's editions, whose placeholder deliberately has
//     no cross-domain link - see excluded.njk - or a caller with no domain)
//     the name is plain text: the span keeps its class and data attribute for
//     the See also pruning below and for tooling, and carries no mark.
//
// The fragment and query are kept on the onward link, so a link to a heading
// lands on that heading there.

/**
 * @param {string} html rendered page content
 * @param {Set<string>|Map<string,string>|Iterable<string>} excludedUrls URLs (with trailing slash, no prefix) of pages this build excludes; a Map gives each one's carrying domain
 * @param {object} [opts]
 * @param {string} [opts.prefix="/star-rangers"] the hardcoded URL prefix the corpus writes
 * @param {boolean} [opts.offsite=false] whether this edition may link a reader to another domain
 * @returns {string}
 */
function unlinkExcluded(html, excludedUrls, opts = {}) {
  const prefix = opts.prefix || "/star-rangers";
  const set = excludedUrls instanceof Set || excludedUrls instanceof Map ? excludedUrls : new Set(excludedUrls || []);
  if (!set.size || typeof html !== "string" || !html.includes("<a")) return html;
  const out = html.replace(ANCHOR, (whole, before, href, after, inner) => {
    const full = normalisePath(href);
    const url = full.startsWith(prefix + "/") ? full.slice(prefix.length) : full;
    if (!set.has(url)) return whole;
    const domain = opts.offsite && set instanceof Map ? set.get(url) : null;
    if (domain) {
      const hash = href.indexOf("#");
      const query = href.indexOf("?");
      const cut = [hash, query].filter((i) => i >= 0);
      const tail = cut.length ? href.slice(Math.min(...cut)) : "";
      return `<a class="offsite-link" href="https://${domain}${url}${tail}" title="Not in this edition. Read it on ${domain}">${inner}</a>`;
    }
    return `<span class="gated-link" data-gated-url="${url}">${inner}</span>`;
  });
  return pruneSeeAlso(out);
}

// A "See also" paragraph is a list of pointers and nothing else, so an entry
// this edition cannot follow is a dead end rather than a name in a sentence
// (Dermot, 2026-11-24, on told.fianilchruinne.com's Fliade page, where all
// four entries were dotted spans). In such a paragraph the gated entries are
// dropped, the survivors rejoined with commas, and a paragraph with none left
// is removed. Running prose keeps the 2026-10-09 rule above. A paragraph is
// touched only if it is nothing but links, gated spans and separators.
const SEE_ALSO = /<p>(\s*See also:\s*)([\s\S]*?)<\/p>\n?/g;
const ITEM = /<a\b[^>]*>[\s\S]*?<\/a>|<span class="gated-link"[^>]*>[\s\S]*?<\/span>/g;
// What may sit between the items of a pure list: commas, "and", a closing
// full stop, whitespace.
const SEPARATORS = /^(\s|,|\.|;|\band\b)*$/;

function pruneSeeAlso(html) {
  if (!html.includes("gated-link") || !html.includes("See also:")) return html;
  return html.replace(SEE_ALSO, (whole, lead, body) => {
    if (!body.includes("gated-link")) return whole;
    const items = body.match(ITEM) || [];
    if (!items.length || !SEPARATORS.test(body.replace(ITEM, ""))) return whole;
    const live = items.filter((it) => !it.startsWith('<span class="gated-link"'));
    if (!live.length) return "";
    return `<p>${lead}${live.join(", ")}.</p>${whole.endsWith("\n") ? "\n" : ""}`;
  });
}

module.exports = { unlinkExcluded, normalisePath, pruneSeeAlso };
