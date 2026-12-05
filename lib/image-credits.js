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
//   kind  - "photographed" (the default) or "painted".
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

const KINDS = ["photographed", "painted"];

const IMAGE_CREDITS = {
  // The default edition's 24 (lib/plates.js), checked against each page on
  // 5 December 2026. Awaiting Dermot's approval in the pull request.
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
  // /lore/the-generation-ark-era/ - Currach era: nobody in the cast was there.
  "lore/the-generation-ark-era.jpg": {  },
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
  // /characters/ilyare/ - Placed only in Freyari, where the one camera on record is an unnamed Federation probe.
  "characters/ilyare.jpg": {  },
  // /characters/isren-farrowkin/ - A fellow delegate to the Fourfold Accord on Verdance.
  "characters/isren-farrowkin.jpg": { by: "ruvel-swardkin", name: "Ruvel Swardkin" },
  // /lore/planets/trigrian/ - Survey Corps Ecology Branch, and Trigrian has a standing survey window; outside her 2826 survey. Weak.
  "lore/trigrian.jpg": { by: "elsha-rootkin", name: "Elsha Rootkin" },
  // /lore/cairn-trust/ - Went out in the mid-2810s as a Cairn Trust safety officer on a charter world.
  "lore/cairn-trust.jpg": { by: "anne-wender", name: "Anne Wender" },
};

const VERB = { photographed: "Photographed by", painted: "Painted by" };
const UNNAMED = { photographed: "Photographer not in the record", painted: "Painter not in the record" };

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
