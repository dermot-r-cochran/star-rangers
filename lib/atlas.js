// The Atlas's third step: a place that sits inside another place. The page
// groups by galaxy and then by star system; a wood on Mars, or a habitat in
// orbit round Titan, is inside a world rather than beside it. A place says so
// with `within: "<title of the other place>"` in its front matter
// (Dermot, 24 December 2026).

const titleOf = (entry) => String((entry && entry.data && entry.data.title) || "");
const withinOf = (entry) => String((entry && entry.data && entry.data.within) || "").trim();

// entries: the places of one star system, in the order the page lists them.
// returns: [{ place, inside: [entry] }], places in the same order, each with
// the places that sit inside it. A place whose parent is not in this list
// (another edition may not carry it) stands on its own, so nothing drops out
// of the map. A place inside a place inside a third is listed under the third.
function nestPlaces(entries) {
  const list = Array.isArray(entries) ? entries : [];
  const byTitle = new Map(list.map((e) => [titleOf(e), e]));
  const rootOf = (entry) => {
    const seen = new Set();
    let at = entry;
    while (withinOf(at) && byTitle.has(withinOf(at))) {
      if (seen.has(at)) return entry; // a loop in the front matter: show it alone
      seen.add(at);
      at = byTitle.get(withinOf(at));
    }
    return at;
  };
  const inside = new Map();
  for (const e of list) {
    const root = rootOf(e);
    if (root !== e) inside.set(root, [...(inside.get(root) || []), e]);
  }
  return list.filter((e) => rootOf(e) === e).map((place) => ({ place, inside: inside.get(place) || [] }));
}

module.exports = { nestPlaces };
