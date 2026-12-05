// IN-STORY CREDITS FOR PICTURES - who in the record took each picture.
//
// Dermot, 5 December 2026: "In general judge each generated image as it was
// taken by a fictional photographer and being judged by a fictional camera
// club" (story-bible/images.md, Conventions), then "The plates section of each
// edition could be associated with in-story fictional photographers", and,
// for his own frames, "Even if re-using one of my own photographs you may give
// fictional credit to one of my own characters."
//
// WHY ONE REGISTER KEYED BY IMAGE. The same picture sits on several editions'
// Plates pages (lib/plates.js), and a picture has one taker however many
// selections carry it. So a credit belongs to the file, not to an edition's
// list, and not to a page's front matter either: a page may borrow another
// page's picture (lib/lore-image.js), and the credit must follow the picture.
// The key is the path below src/images/, as lib/plates.js resolves it.
//
// WHAT A CREDIT IS.
//   by    - the slug of the character page (src/characters/<by>.md) of the
//           person, robot or mind who took it; omitted when the record does
//           not name the taker.
//   name  - the name shown when the edition does not carry that page, so the
//           credit never links a reader to a "Not included" placeholder.
//           A name with no `by` is a taker with no page of their own: a
//           photographer devised for the credit, historical ones included
//           (Dermot, 5 December 2026: "in-story historical photographers are
//           allowed"), or a camera the record names. Each devised taker is
//           kept in story-bible/images.md (Plate photographers) so the same
//           person stays the same person.
//   kind  - "photographed" (the default), "painted" or "drawn".
// The comment on each entry is the reason the credit holds: where the record
// puts that character, and why they could have been there.
//
// THE RULES (scripts/check-plates.js, in npm test):
//   - the image exists, and `by`, when given, names a character page;
//   - nobody is credited with their own portrait (the credited page's own
//     `image` is not this file);
//   - `kind` is one of KINDS;
//   - no credit on a third-party picture or a card (src/_data/provenance.json):
//     another person's photograph keeps its real credit, and Dermot uses no
//     one else's except the James Webb image and his own About portrait
//     (Dermot, 5 December 2026). His own frames may carry a fictional credit.
// What the check cannot test is canon: each credit asserts that this person
// was there, so it must not contradict their page (where they were posted,
// when they lived, what body they have). A camera club, an award or a score
// stays in story-bible/images.md; only the name reaches a page.
//
// Credits are canon and are Dermot's to approve. Absent a credit, a plate
// shows none.

const KINDS = ["photographed", "painted", "drawn"];

const IMAGE_CREDITS = {
  // Every picture on every edition's Plates page (lib/plates.js), checked
  // against the credited character's page on 5 December 2026. The blanks
  // were filled later that day at his "Plate photographers not yet on the
  // record; in-story historical photographers are allowed", and only two
  // stay blank, each for the reason on its line.
  //
  // The default edition's 24.
  // /lore/planets/drithane/ - The valley's warden, who walks the dark-down on crossing nights (her page).
  "lore/drithane.jpg": { by: "sorcha-nic-dhiarmada", name: "Sorcha Nic Dhiarmada" },
  // /characters/sorcha-nic-dhiarmada/ - Of Drithane; nothing on either page rules out a night in the valley. The weakest kept credit.
  "characters/sorcha-nic-dhiarmada.jpg": { by: "lorien-the-wanderer", name: "Lorien of Drithane" },
  // /characters/orla-shepherd/ - Holds the croft next to Orla's in the Boirinn Uplands (her page).
  "characters/orla-shepherd.jpg": { by: "sorcha-shepherd", name: "Sorcha Shepherd" },
  // /lore/planets/kingdom-of-the-five-islands/ - Field Officer at the standing delegation's compound on Vellamar.
  "lore/archipelago-palm-avenue.jpg": { by: "emma-la-chapelle", name: "Emma la Chapelle" },
  // /characters/isserith/ - A Full Wings guild reader on Prismere and once a scout of a lumenspire settlement; Halle Ostrander's Prismeri plates are paintings, and her survey is undated.
  "characters/isserith.jpg": { by: "orisseth", name: "Orisseth" },
  // /lore/planets/fliade/ - The Fliade surface party's instrument specialist, who runs its imager.
  "lore/planets/fliade.jpg": { by: "toma-egede", name: "Toma Egede" },
  // /characters/stone-first/ - Fliade surface party; the survey logs adults of the Told at the margin.
  "characters/stone-first.jpg": { by: "aravena", name: "Aravena" },
  // /lore/greenward-habitat/ - An EVA repair robot working stations from outside, camera built in.
  "lore/greenward-habitat.jpg": { by: "lumbarian", name: "Lumbarian" },
  // /lore/kalypsis-dawn/ - Works starships from outside, in Karla Wender's command.
  "lore/kalypsis-dawn.jpg": { by: "lumbarian", name: "Lumbarian" },
  // /lore/eden-ring-rail/ - The habitat's own mind, which inhabits the structure the rail runs through.
  "lore/eden-ring-rail.jpg": { by: "eden-warden", name: "The Eden Warden" },
  // /characters/rook-7/ - A Detective Inspector of Rook-7's own Constabulary at Threshold Station.
  "characters/rook-7.jpg": { by: "bertram-ashcombe", name: "Bertram Ashcombe" },
  // /characters/agent-barsik/ - Eden's Detective Superintendent, on whose books Barsik's work is filed.
  "characters/agent-barsik.jpg": { by: "rasa-oyelaran", name: "Rasa Oyelaran" },
  // /lore/where-the-weather-stops/ - Lead of the Fliade survey; the page is the Fliade survey's caves.
  "lore/where-the-weather-stops.jpg": { by: "nakagawa", name: "Hesper Nakagawa" },
  // /characters/tissadelle-shepherd/ - Shepherd's mentor from late autumn 2829, when the portrait's age fits.
  "characters/tissadelle-shepherd.jpg": { by: "karla-wender", name: "Karla Wender" },
  // /lore/the-generation-ark-era/ - Currach era, so a devised historical photographer: a hull-watch keeper aboard a sister ark, who took it before the six separated in transit (celtic-union-of-planets.md). Only a camera outside the hull could.
  "lore/the-generation-ark-era.jpg": { name: "Muireann Ní Fhaoláin" },
  // /characters/akkit/ - A gouache artist's impression; the record names no artist.
  "characters/akkit.jpg": { kind: "painted" },
  // /characters/petra-voss/ - Commander of Orbital Five-O, which she commissioned: the task force's view of home.
  "characters/petra-voss.jpg": { by: "kai-larsen", name: "Kai Larsen" },
  // /characters/zara-wayland/ - The Chief Commissioner she answers to; his page names her.
  "characters/zara-wayland.jpg": { by: "dorian-calloway", name: "Dorian Calloway" },
  // /lore/planets/corryn/ - Keeps the shielding at a Corryn Prime settlement; the frame is a tripod shot from the night side.
  "lore/planets/corryn.jpg": { by: "oriane-kessel", name: "Oriane Kessel" },
  // /characters/suvra-kel/ - An Ilveth of Sardain who gives her accounts outdoors at night; Ilveth see heat, so a survey imager. Weak.
  "characters/suvra-kel.jpg": { by: "idrun-hesk", name: "Idrun Hesk" },
  // /characters/ilyare/ - Placed only in Freyari, where the one camera on record is the Federation survey probe carried in the temperate shell (cirrane.md, its clip's caption). A camera, not a person, so nobody is said to have been beside Ilyare.
  "characters/ilyare.jpg": { name: "the Federation survey probe at Cirrane" },
  // /characters/isren-farrowkin/ - A fellow delegate to the Fourfold Accord on Verdance.
  "characters/isren-farrowkin.jpg": { by: "ruvel-swardkin", name: "Ruvel Swardkin" },
  // /lore/planets/trigrian/ - Survey Corps Ecology Branch, and Trigrian has a standing survey window; outside her 2826 survey. Weak.
  "lore/trigrian.jpg": { by: "elsha-rootkin", name: "Elsha Rootkin" },
  // /lore/cairn-trust/ - Went out in the mid-2810s as a Cairn Trust safety officer on a charter world. Painted, not photographed: a generated frame that reads as a photorealistic painting (Dermot, 5 Dec 2026, "Yes, painted").
  "lore/cairn-trust.jpg": { by: "anne-wender", name: "Anne Wender", kind: "painted" },
  // The sciencefiction and fellowship editions' other pictures.
  // Works alone at the Marsh Causeway outpost in 2826, the marsh in the frame (elvira.md).
  "characters/galahad-thorne.jpg": { by: "elvira", name: "Elvira" },
  // Survey team lead at Threshold Station from 2826, the year she arrived (galahad-thorne.md).
  "characters/syra.jpg": { by: "galahad-thorne", name: "Galahad Thorne" },
  // The Ridgemoot's chaplain; the record places him at the Ridgemoot (breanainn-o-se.md).
  "lore/aethelrock.jpg": { by: "breanainn-o-se", name: "Bréanainn Ó Sé" },
  // A gouache natural-history plate; no artist named.
  "characters/kattik.jpg": { kind: "painted" },
  // Works in the Halyx Relay Station liaison office, where Sohrel's colleagues are (tavesh.md). Thin.
  "characters/sohrel.jpg": { by: "tavesh", name: "Tavesh" },
  // The galley is in his own flat on Eden, which Jeeves runs (jeeves.md).
  "characters/jeeves.jpg": { by: "wendell-albercombe", name: "Wendell Albercombe" },
  // Her commander; she perches behind his chair (alala.md).
  "characters/alala.jpg": { by: "kai-larsen", name: "Kai Larsen" },
  // A robot on Eden with optical lenses (jeeves.md).
  "characters/eden-warden.jpg": { by: "jeeves", name: "Jeeves" },
  // Her fleet-priority survey found the Combine's aperture off Threshold, 2831 (tissadelle-shepherd.md).
  "lore/hyperfold-yield-combine.jpg": { by: "tissadelle-shepherd", name: "Tissadelle Shepherd" },
  // Held a Navigation Corps certification rotation early in her career (tissadelle-shepherd.md); no buoy or place is named. Weak.
  "lore/star-rangers-navigation-corps.jpg": { by: "tissadelle-shepherd", name: "Tissadelle Shepherd" },
  // Kept blank: the frame shows boot prints and a lander's pad mark, no page or chapter records a landing, and the Hegemony's early survey teams were Cerebraun, who have no feet. A credit would assert a landing party.
  "lore/sentinel.jpg": {  },
  // Leads the green-hill chapter house where Peran is a novice from 2825 (peran-slade.md).
  "characters/peran-slade.jpg": { by: "asteria-the-sage", name: "Asteria Wessex" },
  // A novice at the same chapter house (peran-slade.md).
  "characters/asteria-the-sage.jpg": { by: "peran-slade", name: "Peran Slade" },
  // A devised Communion chaplain on the rota, which sends every Communion chaplain through Cnoc na mBeach (cnoc-na-mbeach.md).
  "characters/brother-fintan.jpg": { name: "Matthias Ardel" },
  // Eden's own mind, and the hall is Eden's chapter house (ione-marrec.md). Thin.
  "characters/ione-marrec.jpg": { by: "eden-warden", name: "The Eden Warden" },
  // Silhouettes on parchment; no artist named.
  "lore/arilon.jpg": { kind: "painted" },
  // Keeper of the hermitage; the view is from its own wall (cnoc-na-mbeach.md).
  "lore/cnoc-na-mbeach.jpg": { by: "brother-fintan", name: "Brother Fintan" },
  // The same devised chaplain: a habitat congregation's room after the gathering; Communion chaplains serve way-chapels and ships' chaplaincies (cnoc-na-mbeach.md).
  "lore/communion-of-the-called.jpg": { name: "Matthias Ardel" },
  // The same devised chaplain, at first light; the ground and its world stay unnamed.
  "lore/resurrection-and-the-life.jpg": { name: "Matthias Ardel" },
  // Aboard a Currach Fleet ship generations into its voyage; she was born aboard one of the six arks in transit (grainne-ni-chathail.md), which gives neither her hull nor the year.
  "lore/cill-aoife-devotion.jpg": { by: "grainne-ni-chathail", name: "Gráinne Ní Chathail" },
  // The page's cases are settlements on Corryn and Fliade; she keeps the shielding at a Corryn Prime settlement, so a settlement corridor is hers to walk. Weak.
  "lore/what-nobody-certifies.jpg": { by: "oriane-kessel", name: "Oriane Kessel" },
  // The devised chaplain again, as the church-space pages' photographer; the ridge and its one figure stay unplaced. Weak.
  "lore/things-that-are-made.jpg": { name: "Matthias Ardel" },
  // The Vellamar delegation's senior xenolinguist; she is its Kingdom-side contact (ilsabet-marrowtide.md).
  "characters/ilsabet-marrowtide.jpg": { by: "ernesto-strozzi", name: "Ernesto Strozzi" },
  // Works the next shelf in the Abbey scriptorium (oriel-fenwick.md).
  "characters/oriel-fenwick.jpg": { by: "emma-la-chapelle", name: "Emma la Chapelle" },
  // The seven trees at the Marsh Causeway, where she works.
  "lore/dryadic-grove-by-day.jpg": { by: "elvira", name: "Elvira" },
  // A gold diagram; the page names no artist.
  "lore/who-governs-a-universe.jpg": { kind: "drawn" },
  // The devised chaplain again, waiting in an office the page leaves unnamed. Weak.
  "lore/ask-and-it-will-be-reviewed.jpg": { name: "Matthias Ardel" },
  // Sent by Halyard Station to the Council's first session in 2723; served three years (jorun-madaki.md).
  "lore/the-oversight-council.jpg": { by: "jorun-madaki", name: "Jorun Madaki" },

  // The church-space and starquest editions' other pictures.
  // Archive Branch at the Survey Archive in 2826, trained to file a blank as a blank. Weak.
  "lore/what-the-record-refuses.jpg": { by: "benedek-ronai", name: "Benedek Rónai" },
  // In the Charter Ratification Chamber on Signing Day, 2723 (petra-solano.md).
  "lore/formation-of-star-rangers.jpg": { by: "petra-solano", name: "Petra Solano" },
  // Instructor at the Survey Corps' college in 2826 (essarith.md). Weak.
  "lore/star-rangers-proverbs-and-maxims.jpg": { by: "essarith", name: "Essarith" },
  // At the Union shuttle gate with Galen in 2831 (s05e06c01).
  "characters/galen.jpg": { by: "tissadelle-shepherd", name: "Tissadelle Shepherd" },
  // Survey Team Lead at the Marsh Causeway with Elvira in 2826 (galahad-thorne.md).
  "characters/elvira.jpg": { by: "galahad-thorne", name: "Galahad Thorne" },
  // Travel writer who toured Tir na nOg's coast before 2821 and sorts its folk as a field guide sorts birds.
  "lore/moorhen-wetland.jpg": { by: "rosamund-hallam", name: "Rosamund Hallam" },
  // The Governor who commissioned him (petra-voss.md).
  "characters/kai-larsen.jpg": { by: "petra-voss", name: "Petra Voss" },
  // He reports to her at Eden's bureau (rasa-oyelaran.md).
  "characters/wendell-albercombe.jpg": { by: "rasa-oyelaran", name: "Rasa Oyelaran" },
  // She answers to him in the Compact's administration.
  "characters/dorian-calloway.jpg": { by: "zara-wayland", name: "Zara Wayland" },
  // A junior detective on her roster from 2826 (priya-nakamura.md).
  "characters/rasa-oyelaran.jpg": { by: "priya-nakamura", name: "Priya Nakamura" },
  // Writes at the Deck 7 galley table and was a witness in the flour case.
  "characters/marisol-achebe.jpg": { by: "kate-ukrainka", name: "Kate Ukrainka" },
  // A fellow junior detective; Priya's test was on Achebe's rabbit Knopka.
  "characters/priya-nakamura.jpg": { by: "marisol-achebe", name: "Marisol Achebe" },
  // Same Eden Civil Investigations Unit field team (naomi-kestrel.md).
  "characters/rosalind-vey.jpg": { by: "naomi-kestrel", name: "Naomi Kestrel" },
  // Oversees Lucene's welfare (eden-warden.md).
  "characters/lucene-9000.jpg": { by: "eden-warden", name: "The Eden Warden" },
  // Supervised Varn in the fold-approach watch compartment in 2828.
  "characters/iklix-varn.jpg": { by: "zoe-smith", name: "Zoe Smith" },
  // A gouache artist's impression; no painter named.
  "characters/tekka.jpg": { kind: "painted" },
  // Aldera is posted to a rail on Elvira's causeway outpost (aldera.md).
  "characters/aldera.jpg": { by: "elvira", name: "Elvira" },
  // His office took eleven statements at the Deck 7 galley door (muffin.md).
  "characters/muffin.jpg": { by: "wendell-albercombe", name: "Wendell Albercombe" },
  // An Eden investigator who treats every scene as a room that may still be dangerous. Weak.
  "lore/predatory-entities.jpg": { by: "rosalind-vey", name: "Rosalind Vey" },

  // The young-star-rangers, pets and the-told editions' other pictures.
  // Her deputy on Eden's fold-approach watch from late autumn 2826 (zoe-smith.md).
  "characters/zoe-smith.jpg": { by: "tissadelle-shepherd", name: "Tissadelle Shepherd" },
  // Noah turns to Varn as the hatch opens, spring 2828 (noah-adeyemi.md).
  "characters/noah-adeyemi.jpg": { by: "iklix-varn", name: "Iklix Varn" },
  // A gouache artist's impression; no artist named.
  "characters/tikket.jpg": { kind: "painted" },
  // Set the exercise of recording what Thrum drums about, and keeps the log (thrum.md). Weak: no page says a Smart Pet carries a camera.
  "characters/thrum.jpg": { by: "bubochka", name: "Bubochka" },
  // A junior detective of the bureau whose filing room Bubochka lives in.
  "characters/bubochka.jpg": { by: "priya-nakamura", name: "Priya Nakamura" },
  // Knopka's keeper; the frame is her Eden apartment (knopka.md).
  "characters/knopka.jpg": { by: "marisol-achebe", name: "Marisol Achebe" },
  // Followed the rabbit's line of sight in the Saunders transfer berth (zhulik.md).
  "characters/zhulik.jpg": { by: "rasa-oyelaran", name: "Rasa Oyelaran" },
  // Holds the Marsh Causeway outpost Nessa sent the young Aldera toward from Carraig Ban (nessa.md); the visit to the island is asserted, not recorded. Weak.
  "characters/nessa.jpg": { by: "elvira", name: "Elvira" },
  // The nest is in her wool shed in Gleann na gCaorach (bumble.md).
  "characters/bumble.jpg": { by: "sorcha-nic-dhiarmada", name: "Sorcha Nic Dhiarmada" },
  // Grows on terrace five and chairs the Terrace Committee; the frame is a terrace trough.
  "characters/lev.jpg": { by: "tomas-brennock", name: "Tomas Brennock" },
  // Eden's mayor, an adult on the terraces; nothing places her elsewhere (tomas-brennock.md).
  "characters/tomas-brennock.jpg": { by: "imogen-petrakis", name: "Imogen Petrakis" },
  // Her former partner, whose casework takes him through Deck 7 twice a month.
  "characters/kate-ukrainka.jpg": { by: "wendell-albercombe", name: "Wendell Albercombe" },
  // Runs the junction imager that recorded the Told's adults at the margin.
  "characters/went-round.jpg": { by: "toma-egede", name: "Toma Egede" },
  // Carries the relay unit and found it on the line; the frame shows it on the silt (teddy.md).
  "characters/teddy.jpg": { by: "aravena", name: "Aravena" },
  // Kept blank: the warm's open floor, where no up-person has been (went-round.md), so any taker would contradict the page.
  "characters/keeps-a-hand-on-it.jpg": {  },
  // Survey lead working the junction with Aravena, 2831-35 (nakagawa.md).
  "characters/aravena.jpg": { by: "nakagawa", name: "Hesper Nakagawa" },
  // On Fliade from 2833 and at the junction in Heard By (odile-ferrant.md).
  "characters/nakagawa.jpg": { by: "odile-ferrant", name: "Odile Ferrant" },
  // Instrument specialist; she countersigned his docket at the surface post (odile-ferrant.md).
  "characters/odile-ferrant.jpg": { by: "toma-egede", name: "Toma Egede" },
};

const VERB = { photographed: "Photographed by", painted: "Painted by", drawn: "Drawn by" };
const UNNAMED = { photographed: "Photographer not in the record", painted: "Painter not in the record", drawn: "Artist not in the record" };

/**
 * The credit line for one image, resolved against the pages this build
 * carries.
 *
 * @param {string} rel - path below src/images/
 * @param {Set<string>} [carried] - character page URLs (without the
 *   /star-rangers prefix) this build carries
 * @returns {null | {text: string, name?: string, url?: string}}
 */
function creditFor(rel, carried = new Set()) {
  const credit = IMAGE_CREDITS[rel];
  if (!credit) return null;
  const kind = credit.kind || "photographed";
  if (!credit.name) return { text: UNNAMED[kind] };
  const out = { text: VERB[kind], name: credit.name };
  const page = credit.by ? `/characters/${credit.by}/` : null;
  if (page && carried.has(page)) out.url = `/star-rangers${page}`;
  return out;
}

module.exports = { KINDS, IMAGE_CREDITS, creditFor };
