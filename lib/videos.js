"use strict";

// The clips and films that get a watch page of their own (/watch/<id>/), so
// that video search can index them. Google indexes a video only where it is
// the main content of its page; embedded half-way down a lore entry it is
// "not on a watch page" and is skipped, which is why none of these appeared
// in a video search (Dermot, 7 November 2026). The host page stays the
// video's home: the watch page shows the player, the caption the host page
// already carries, and a link back.
//
// `page` is the host page's URL as Eleventy gives it; a watch page builds
// only where the edition carries that page (the watchVideos collection in
// .eleventy.js). `caption` is the italic line under the player on the host
// page, copied as it stands; where the host page has none, the host page's
// own `description` is used. `uploadDate` is the day the file was added to
// the repository. Duration is read from the file itself (lib/mp4-info.js).
//
// `impressionOf` (the Journal's films only) is the chapter or lore page the
// film is an impression of. The watch page names it, and the VideoObject
// carries it as `about`, so a search for the chapter can find the film. It
// links one way only: the chapter or lore page does not link the film back
// (Dermot, 18 November 2026, choosing the watch page only), so each Journal
// entry's "not linked from the chapter it comes from" stays true and nothing
// waits on a rough cut's polish.
//
// baby-universe.mp4 is left out: it has no poster frame, and a VideoObject
// without a thumbnail is not eligible for video results. It gets a watch
// page when a poster is cut for it.
const VIDEOS = [
  { id: "the-honest-dark", page: "/lore/the-honest-dark/", uploadDate: "2026-10-08",
    caption: "A hillside instrument's ten seconds of a drithle run over a Drithane valley, the settlement below it unlit." },
  { id: "quern", page: "/lore/planets/quern/", uploadDate: "2026-10-08",
    caption: "Ten seconds from a fixed camera at the Millrace, looking along the rain toward the storm wall." },
  { id: "the-generation-ark-era", page: "/lore/the-generation-ark-era/", uploadDate: "2026-10-08",
    caption: "Ten seconds from a hull mount on a Currach-era ark's spine, looking aft, the drum turning." },
  { id: "cirrane", page: "/lore/planets/cirrane/", uploadDate: "2026-11-04",
    caption: "Ten seconds from a Federation survey probe's camera, carried in the temperate shell and looking along the shear between two bands." },
  { id: "prismere", page: "/lore/planets/prismere/", uploadDate: "2026-11-04",
    caption: "Ten seconds from a survey camera at the edge of a lumenspire grove at dusk, looking up as driftjellies ride a thermal." },
  { id: "twenty-nine-of-thirty-one", page: "/seasons/s21/e05/s21e05c01/", uploadDate: "2026-12-22",
    caption: "About twenty seconds from a small record camera on the open rock: the camp's link mast, the first of its movement, twelve seconds, and the rest of it." },
  { id: "noondark", page: "/lore/planets/noondark/", uploadDate: "2026-12-17",
    caption: "Ten seconds from a fixed camera on open ground at noon, looking across the plain to a far ridge as the last of the sunlight goes." },
  { id: "saltmere", page: "/lore/planets/saltmere/", uploadDate: "2026-11-04",
    caption: "Ten seconds from a fixed camera on a mooring tower's upper rail, looking across open water at a platform hull riding its cables." },
  { id: "fliade", page: "/lore/planets/fliade/", uploadDate: "2026-11-04",
    caption: "Ten seconds from a survey camera in a cavern, where water drips into a pool under the fungi's steady light." },
  { id: "winterbourne", page: "/lore/planets/winterbourne/", uploadDate: "2026-11-04",
    caption: "Ten seconds from a camera at the scarp foot in late summer, as an ascent javelin climbs from beyond the down." },
  { id: "sentinel", page: "/lore/planets/sentinel/", uploadDate: "2026-11-04",
    caption: "Ten seconds walking toward a survey receiver on the plain, the neighbouring world low on the horizon." },
  { id: "verdance", page: "/lore/planets/verdance/", uploadDate: "2026-11-04",
    caption: "Ten seconds from a survey camera at a terrace edge, looking down on forest, fen and grassland, and the flood-gate across the fen." },
  { id: "the-last-corridor", page: "/seasons/s00/e01/s00e01c02/", uploadDate: "2026-11-19",
    caption: "Ten seconds from a fixed camera on the passage wall: one person walking the last corridor to the airlock, and three at the hatch who do not move." },
  { id: "the-nine-seconds", page: "/seasons/s00/e02/s00e02c02/", uploadDate: "2026-11-19",
    caption: "Ten seconds from a recording unit held in the back row of the gallery, after the sentence: the chamber stays quiet, and one head turns." },
  { id: "a-name-the-charter-didnt-print", page: "/seasons/s00/e03/s00e03c02/", uploadDate: "2026-11-19",
    caption: "Ten seconds from a fixed camera in a corner of the reception hall: one woman at the window at dusk, and a glass held out once toward it." },
  { id: "the-sound-under-the-gate", page: "/seasons/s01/e00/s01e00c00/", uploadDate: "2026-12-17",
    caption: "Eight seconds from a camera carried a few steps behind on the road to the abbey: the cat's ears go back and she goes still on the woman's shoulder, and then the walk stops." },
  { id: "the-vanes-going-out", page: "/seasons/s01/e00/s01e00c08/", uploadDate: "2026-11-20",
    caption: "Ten seconds from a fixed camera on the terrace in the low sun: the open vanes turn a little further toward the light, and the one beside her does not move." },
  { id: "two-and-dark", page: "/seasons/s01/e00/s01e00c10/", uploadDate: "2026-11-20",
    caption: "Ten seconds from a fixed camera on the shingle at dusk: two flashes, and the dark after them." },
  { id: "the-spit-in-the-gale", page: "/seasons/s01/e01/s01e01c03/", uploadDate: "2026-11-20",
    caption: "Ten seconds from a fixed camera at the shore end of the spit: three walk out toward the tower into the gale, and nobody turns." },
  { id: "she-sat-down", page: "/seasons/s01/e02/s01e02c04/", uploadDate: "2026-11-30",
    caption: "Ten seconds from the monitoring camera in the wall of the transit bay: he gets his breath back on the floor, and her hands go on shaking." },
  { id: "dryadic-trees", page: "/lore/dryadic-trees/", uploadDate: "2026-11-30",
    caption: "Ten seconds from a fixed survey camera at the edge of the marsh: one breath of wind crosses the grove, through the reeds first and then, a moment behind it, through the leaves." },
  { id: "the-hum-in-the-arms", page: "/seasons/s11/e01/s11e01c02/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a record camera in the passage: the youngest walking on with the unit held close, and then, at the hum, not moving at all." },
  { id: "the-timing", page: "/seasons/s04/e02/s04e02c01/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a record camera in the bonded hall: a sealed cradle swinging against its calibrated spring, each swing the same as the last." },
  { id: "choosing-to-be-seen", page: "/seasons/s01/e03/s01e03c01/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a low camera at the edge of the causeway at dusk: Aldera waits in the reeds, then steps out onto the stones and sits facing the two of them." },
  { id: "the-eye", page: "/seasons/s02/e03/s02e03c02/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a camera on the ground at the edge of the track: Bran flat, a creep, a drop, and the start of another, his eyes never leaving the same point." },
  { id: "the-hatch", page: "/seasons/s03/e03/s03e03c02/", uploadDate: "2026-12-01",
    caption: "Ten seconds from the hatchway of the watch compartment after midnight: three backs to the door, the six lights, and the hatch closing again." },
  { id: "the-drift", page: "/seasons/s05/e06/s05e06c03/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed camera on the sea wall before dawn: the lights go up the line in one direction, at one pace, and none comes back." },
  { id: "an-inspector-being-driven", page: "/seasons/s02/e09/s02e09c01/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed camera at floor height, at night: the housekeeping unit on its way back from the records room, and Barsik riding it, upright, the bag in his mouth." },
  { id: "the-kettle", page: "/seasons/s07/e01/s07e01c02/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed camera inside the kitchen door: the kettle comes to the boil, and she waits with her hand on it." },
  { id: "the-grey-and-the-gold", page: "/seasons/s06/e01/s06e01c01/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed camera high on the hillside over the Boirinn Uplands: grey first, then the gold, on the wood, then the pasture, then the house." },
  { id: "the-circuit", page: "/seasons/s10/e01/s10e01c06/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed record camera on the dock ring's upper gallery: the raven glides away down the ring at her own pace, and the gallery watches her go." },
  { id: "out", page: "/seasons/s03/e02/s03e02c04/", uploadDate: "2026-12-01",
    caption: "Ten seconds from the record camera at the end of the corridor: the Chief Ranger walks away past the floor's door, at one pace, and does not look back." },
  { id: "tide-over-the-stone", page: "/seasons/s13/e02/s13e02c01/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed camera on the terrace at the evening office: the tide comes in over the catchment stones, each swell a little further up than the last." },
  { id: "the-stylus", page: "/seasons/s06/e02/s06e02c01/", uploadDate: "2026-12-01",
    caption: "Ten seconds from a fixed record camera inside the office door: she holds the stylus over the closed document, lays it down, and looks up at him." },
  { id: "the-third-strike", page: "/seasons/s05/e01/s05e01c01/", uploadDate: "2026-12-02",
    caption: "Ten seconds from a fixed record camera at the corridor junction: three strikes on the rib, each ringing as two tones a fraction apart, and only after the third does she open her eyes." },
  { id: "the-half-tone", page: "/seasons/s08/e01/s08e01c01/", uploadDate: "2026-12-02",
    caption: "Ten seconds from a fixed camera in the grass at the end of dusk: the light going, the lamp in the doorway, and three hives, two in one voice and the third a half-tone low." },
  { id: "the-step-back", page: "/seasons/s09/e01/s09e01c02/", uploadDate: "2026-12-02",
    caption: "Nine seconds from a camera low in the corridor: he laughs, the Deputy takes one step back, and his face closes." },
  { id: "the-stylus-taken-up", page: "/seasons/s07/e01/s07e01c01/", uploadDate: "2026-12-02",
    caption: "Ten seconds from a fixed record camera at the end of the desk: the stylus lying beside the grey record, and then her hand on it, lifting it." },
  { id: "the-wind-comes-back", page: "/seasons/s01/e03/s01e03c02/", uploadDate: "2026-12-02",
    caption: "Ten seconds from a fixed camera at the edge of the grove before dawn: dead calm, and then the wind coming back through the twigs." },
  { id: "the-light-went-with-them", page: "/seasons/s14/e01/s14e01c04/", uploadDate: "2026-12-02",
    caption: "Ten seconds from a fixed record camera at the side of the silt: the rock moved once, the up-person going back through the crack, and the light going with them." },
  { id: "the-step-that-moved", page: "/seasons/s09/e01/s09e01c05/", uploadDate: "2026-12-02",
    caption: "Nine seconds from a fixed record camera behind Smith's shoulder: the Deputy walks the length of the room and stops at the desk, and both of them look down at the floor." },
  { id: "the-stylus-put-down", page: "/seasons/s03/e02/s03e02c02/", uploadDate: "2026-12-02",
    caption: "Ten seconds from a record camera level with the sill: the stylus held above the blank log, and then laid down beside it." },
  { id: "lev-four-seconds", page: "/characters/lev/", uploadDate: "2026-12-03",
    caption: "Sixteen seconds from a recording device on the rim of the bin at the end of the walkway: the deck hears the word come out of the wall, then closes round the hatch and walks on." },
  { id: "the-light-on-the-girder", page: "/seasons/s04/e01/s04e01c02/", uploadDate: "2026-12-03",
    caption: "Ten seconds from a record camera fixed under the dock ring's roof: the light runs the length of the rib first, and then the raven comes in and lands on it." },
  { id: "the-tide-of-lights", page: "/seasons/s02/e03/s02e03c01/", uploadDate: "2026-12-03",
    caption: "Ten seconds from a survey camera fixed at the turn of the hill lane: the windows go out down the valley, far end first and the nearest house last, and only the red points stay lit." },
  { id: "the-half-beat", page: "/seasons/s05/e06/s05e06c01/", uploadDate: "2026-12-03",
    caption: "Ten seconds from a fixed camera at the edge of the rough ground: the wind takes the weeds first, and the trees in the hollow a third of a second after them." },
  { id: "the-warm-edge", page: "/seasons/s06/e01/s06e01c03/", uploadDate: "2026-12-03",
    caption: "Ten seconds from a fixed camera under the two great trees: the light warms at the left edge and nowhere else, nothing comes in, and the birds lift their heads toward it." },
  { id: "forty-seconds-at-the-passage-mouth", page: "/seasons/s12/e02/s12e02c01/", uploadDate: "2026-12-03",
    caption: "Ten seconds from the imager on its stand at the junction: the passage mouth empty, then the shape standing in it between one frame and the next, then empty again. The forty seconds are four here." },
  { id: "the-light-going-round", page: "/seasons/s12/e02/s12e02c03/", uploadDate: "2026-12-03",
    caption: "Ten seconds from a record camera just inside the crack, before the kneeling: the lamp goes out to the side, lands on the first one's coat, and goes round the other." },
  { id: "the-light-out-of-the-wall", page: "/seasons/s12/e01/s12e01c04/", uploadDate: "2026-12-04",
    caption: "Ten seconds from a record camera far back across the floor of the warm: the amber goes out of the near wall, and the same light gathers in the middle of the ring, in nobody's place." },
  { id: "it-fell", page: "/seasons/s11/e05/s11e05c01/", uploadDate: "2026-12-11",
    caption: "Ten seconds from a small record camera low on the silt of the line: the mouth of the crack, a stone out of the dark of it, a knock on the bare rock, a smaller knock, a smaller one, and the stone where it came to rest." },
  { id: "odonata-raise-your-banners", page: "/codex/odonata-raise-your-banners/", uploadDate: "2026-10-07" },
  { id: "borrow-the-angle", page: "/codex/borrow-the-angle/", uploadDate: "2026-10-07" },
  { id: "the-long-white-trail", page: "/journal/the-long-white-trail/", uploadDate: "2026-10-29", impressionOf: "/lore/lunasa/",
    caption: "Made as a trailer in Grok Imagine's Director from this site's address, then remade after it was asked to reread the site. The generator wrote the narration and everything in it. An impression, not the record." },
  { id: "the-up-peoples-first-stone", page: "/journal/the-up-peoples-first-stone/", uploadDate: "2026-11-06", impressionOf: "/seasons/s11/e01/s11e01c05/",
    caption: "Made in Grok Imagine's Director from a written brief. The narration comes mostly from the chapter's own words. An impression, not the record." },
  { id: "the-character-of-the-light", page: "/journal/the-character-of-the-light/", uploadDate: "2026-11-17", impressionOf: "/seasons/s01/e01/s01e01c03/",
    caption: "A rough cut made as a chain of 10-second clips in Grok Imagine, each new shot started from a still. The sound is Grok's own. An impression, not the record." },
  { id: "the-last-leg", page: "/journal/the-last-leg/", uploadDate: "2026-12-25", impressionOf: "/seasons/s01/e01/s01e01c04/",
    caption: "Fifty-two seconds, made as four clips in Grok Imagine and cut together locally: a night watch, a painted crossing, a waking, and a page on a wall. One line is spoken. An impression, not the record." },
  { id: "universal-cosmic-stardate", page: "/lore/universal-cosmic-stardate/", uploadDate: "2026-12-11",
    caption: "How the date is kept: an explainer, 35 seconds. This page in short, read aloud in the voice of Hester Quaile of the Standards Office ephemeris desk, over this page's picture and that of Timekeeping and the Common Record. The words are the page's own." }
];

module.exports = { VIDEOS };
