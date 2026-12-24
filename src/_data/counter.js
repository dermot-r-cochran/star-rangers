// Config for the optional page counter (GoatCounter, https://www.goatcounter.com),
// read by src/_includes/counter.njk and the About page.
//
// WHERE IT COUNTS. Two ways on, and otherwise off:
//
//   1. GOATCOUNTER_CODE, the account name in https://<code>.goatcounter.com,
//      passed by .github/workflows/deploy.yml from a repository variable: the
//      GitHub Pages build of fianilchruinne.com.
//   2. SITE_DOMAIN naming one of this project's own editions in
//      lib/editions.js (Dermot, 2026-12-24: "yes I want it for the editions").
//      They share EDITIONS_CODE's account, with the domain at the front of each
//      path, so the same chapter on two editions is two lines, not one.
//
// NOT on an edition with an About page of its own (`about`: the children's
// tier). That page does not carry "What this site counts", and the site never
// counts without saying so. NOT on staging or archive builds (noindex), and
// NOT on a fork: it inherits no repository variable, and its domain is not in
// the tracked registry (editions.local.json is deliberately not consulted).
//
// The editions' Content-Security-Policy (src/static/.htaccess) names both
// hosts; test/counter.test.js keeps the two files in step.
//
// The script is GoatCounter's pinned version 5 with its published integrity
// hash: if the file ever changed, browsers would refuse to run it. To move to
// a newer version, take both lines from
// https://www.goatcounter.com/help/countjs-versions
const { EDITIONS } = require("../../lib/editions");

// Empty this to stop counting on every edition.
const EDITIONS_CODE = "fianilchruinne";

const SCRIPT = "https://gc.zgo.at/count.v5.js";
const INTEGRITY = "sha384-atnOLvQb9t+jTSipvd75X2yginT4PjVbqDdlJAmxMm+wYElFmeR6EmLP5bYeoRVQ";

// The domain of this build's edition if it is one that counts, or "".
function countedEdition() {
  if (String(process.env.SITE_NOINDEX || "").toLowerCase() === "true") return "";
  const domain = String(process.env.SITE_DOMAIN || "").trim().toLowerCase().replace(/\/+$/, "");
  const edition = EDITIONS.find((e) => (e.domains || []).includes(domain));
  return edition && !edition.about ? domain : "";
}

module.exports = function () {
  const named = String(process.env.GOATCOUNTER_CODE || "").trim().toLowerCase();
  const edition = named ? "" : countedEdition();
  const code = named || (edition && EDITIONS_CODE);
  if (!code) return { enabled: false };
  // Fail the build rather than publish a counter that silently counts nothing.
  if (!/^[a-z0-9][a-z0-9-]*$/.test(code)) {
    throw new Error(
      `GOATCOUNTER_CODE must be the account name alone (letters, digits, hyphens), not "${code}"`
    );
  }
  return {
    enabled: true,
    // "" on the canonical site; "/sciencefiction.site" and so on elsewhere.
    pathPrefix: edition && `/${edition}`,
    endpoint: `https://${code}.goatcounter.com/count`,
    script: SCRIPT,
    integrity: INTEGRITY
  };
};
