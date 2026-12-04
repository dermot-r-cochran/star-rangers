/*
 * Reader's presentation mode, restored before first paint.
 *
 * Loaded from <head> by src/_includes/base.njk WITHOUT `defer`, so it runs
 * before the body is parsed or painted - the same guarantee the inline script
 * it replaces gave. It is a file rather than inline because every cPanel
 * edition's Content-Security-Policy (src/static/.htaccess) allows scripts from
 * 'self' only, with no 'unsafe-inline', and blocked the inline version on
 * every page load (found 2026-12-04).
 *
 * The valid modes come from data-presentation-modes on <html>, which base.njk
 * fills from lib/editions.js PRESENTATION_MODES via .eleventy.js, so the list
 * cannot drift. An unrecognised stored value (a retired mode, a hand-edited
 * key) is ignored, since applying it would select no CSS at all. On any
 * failure - localStorage ACCESS itself throws in some privacy modes - the
 * edition's own data-presentation stands: a correct page, just not this
 * reader's preference. The storage key is shared with presentation.js.
 */
(function () {
  try {
    var root = document.documentElement;
    var modes = (root.getAttribute("data-presentation-modes") || "").split(" ");
    var stored = window.localStorage.getItem("fi:presentation-mode");
    if (stored && modes.indexOf(stored) !== -1) {
      root.setAttribute("data-presentation", stored);
    }
  } catch (err) { /* storage unavailable - keep the edition's mode */ }
})();
