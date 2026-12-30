# Starship design — the principles the record already holds, and the blueprints the prompts quote

Planning note; not rendered on the site. Written 7 October 2026 at Dermot's
three directions of that evening, verbatim: *"Derive spaceship images from
design principles and detailed blueprints where possible."*, *"How would that
generation ark rotate to provide centrifugal gravity while still moving
forward or did it provide enough thrust to simulate earth like gravity?"*, and
*"Add story bible notes, lore pages or an artefact if needed for the detailed
starship designs and blueprints."* The fourth sibling of `species-design.md`,
`mind-design.md` and `language-design.md`: what the published record already
forces about every hull, station and platform in it, worked into numbers a
prompt can quote, with the open items marked as his. Nothing here is canon
until a lore page says it; everything here is derived from pages that are.

**Verify before trusting.** Each principle cites the page it comes from. A
blueprint figure not cited is a derivation from real physics and is marked
*derived*; a figure a page states is marked *canon*.

---

## The principles, from the record

1. **Real physics, with one licensed deviation** (`CLAUDE.md`, *Hard science
   fiction by default*). Nothing about a hull may need magic. Weight comes
   from spin or from thrust; heat has to go somewhere; a drive that burns for
   years is not a drive the record has, the old arks apart (principle 14).

2. **Two lawful channels, both slow in their way** (`src/lore/ftl-mechanics.md`,
   canon). Harmonic corridors advance a vessel about a light-year a day and
   need a corridor; folds are long-range and staged, from a low-gradient site
   (L4 or L5 for choice), with a scaffold generated and a hull and a route
   each certified before anything moves. *So:* a fold-capable hull carries a
   scaffold generator and spends its time waiting, and there is no "jump".

3. **The hull and the route are certified by different bodies**
   (`src/lore/fold-transit-catastrophic-failure.md`, canon): the Safety Corps
   certifies the hull against aperture tolerances, the Navigation Corps the
   route. *So:* a hull is built to a standard that can be inspected; its
   margins are its design.

4. **No faster-than-light communication** (`src/lore/weather-on-other-worlds.md`,
   canon). *So:* every ship is on its own once it has gone, and endurance is a
   design figure: the Lee-class carries **eighteen months without resupply**
   (`src/lore/kalypsis-dawn.md`, canon).

5. **Technology does not announce itself** (`src/lore/environmental-technology-design.md`
   and `the-honest-dark.md`, canon): matte displays, grey-box plant, nothing
   that glows for effect. *So:* a hull is dull, patched where it has been
   repaired, and lit almost nowhere. A lit flank is the stock image and is
   wrong on this principle alone.

6. **Weight is spun** where people live long. The record's worked example is
   New London (`src/lore/new-london-space-habitat.md`, canon): three Stanford
   tori of **1.5 km diameter**, **a shade under 1.1 rpm** for Earth-standard
   weight at the rim, docking and zero-g work at a **non-rotating hub**. Eden's
   residential decking is on **the inner rim of its spin ring**
   (`src/lore/eden-ring-rail.md`, canon). The formula a prompt can use:
   *g = ω² r*; for 1 g, r (metres) ≈ 895 / rpm². One rpm needs 895 m radius;
   two rpm, 224 m; three rpm, 99 m. Below about 2 rpm most people adapt; above
   4 rpm few do. *So:* a small ring spins fast and runs under a full g, a
   large one spins slowly, and a ship's drum is short-radius and fast.

7. **Spin and thrust do not fight.** A spinning hull can thrust along its spin
   axis: the floor stays the outer wall and the thrust adds a slight tilt to
   "down", aft. Arks and liners spin about their line of travel. A vessel that
   must point instruments precisely counter-rotates two drums so the whole
   ship carries no net angular momentum.

8. **Heat goes to radiators**, which are large, flat, plain and the most
   visible thing on any working hull (`src/lore/orbital-compute-complexes.md`'s
   image is the record's one picture of them). A platform that renders
   anything (`src/lore/hyperfold-yield-combine.md`) is mostly radiator.

9. **Mixed biologies are a design brief, not a refit** (`src/lore/kalypsis-dawn.md`,
   canon): the Lee-class habitat section has a pressurised aquatic corridor
   with controls that work wet, and reconfigures between missions.

10. **A hull outlives its voyage** (`src/lore/knarrheim.md`, `the-tally.md`,
    canon): the *Nordstjerne*'s pressure hull is load-bearing at the centre of
    a station five centuries on; the Tally's ark is moored to an ice body and
    is still their home. *So:* an old hull in a picture is a kept thing, not a
    wreck.

11. **A crew is sized by the people-work, never the machine-work** (Dermot,
    11 October 2026, on *"[Soft science fiction series] tend to have much larger crews
    than an advanced starship would actually need"*, choosing to record it as a
    principle). Derived from what the record already holds: the *Constant
    Margin* flew with three, *Patience First* with six, Threshold Station runs
    with twenty, a Chthonari contractor crew is four, and the largest crew in
    the record, the Lee-class's forty to sixty, is there for delegates,
    evacuees, a multispecies trauma ward, xenobiology and xenolinguistics,
    because a ship's mind offers candidate readings and never decides what
    anything means (`kalypsis-dawn.md`). *So:* a ship runs with a few; it
    carries more only for what people must do (judgement, care, contact, the
    passengers' needs). No crowd of hands on a bridge, no deck of people turning
    valves a machine would turn.

12. **A High Captain's command ship is a mobile headquarters** (Dermot,
    11 October 2026, verbatim: *"A High Captain's command ship is more like a
    mobile headquarters than a normal starship."*). A High Captain holds flag
    authority over a whole region or theatre (`star-rangers-command-hierarchy.md`),
    and with no faster-than-light communication (principle 4) a theatre's
    headquarters has to travel with its commander: orders, records and the
    people who weigh them cannot outrun the hull that carries them. *So:*
    the ship is sized by its headquarters work under principle 11, staff,
    records, liaison and the business of the region, not by flying it; it
    reads as a working headquarters that moves, closer to a station than a
    cruiser, unarmed like every Ranger hull. Every High Captain has one, and
    sessions of the Council of High Captains and the Triumvirate are hosted
    aboard one (Dermot, same day, verbatim: *"Every High Captain needs a command
    ship especially for hosting a High Triumvirate or High Council session."*;
    read as the record's Triumvirate and Council of High Captains, since *High
    Council* is the Imperium's chamber). Now on the command hierarchy page.
    It is usually slower to arrive than a Line Captain's ship or a Star
    Captain's flagship (Dermot, same day, verbatim: *"Command Ships are often
    slower to arrive than a Line Ship or Star Captain's Flagship"*), which
    also puts a Star Captain's flagship in the record. Class, size and the
    reason for the slower arrival beyond what a headquarters hull is built for
    are his (open items).

13. **Weight has two sources and no third** (Dermot, 2 December 2026,
    verbatim: *"the only gravity substitute is either the acceleration of a
    ship or centrifugal motion of a station"*). Principle 1's *spin or thrust*
    is exhaustive: no gravity plating, no artificial-gravity field, no
    inertial damping, aboard anything. A search of the record that day found
    none to retire. And under principle 14, thrust weight on a working fusion
    hull is thousandths of a g, so **lasting weight is always spun**; thrust
    supplies a slight tilt aft during a burn and a full g or more only in the
    minutes of an ascent (`src/lore/ascent-javelins.md`: *ninety seconds of
    being sat on by the planet*).

14. **Sub-light speed is set by the plant and its radiators** (Dermot,
    2 December 2026, verbatim: *"Sub-light cruising speeds depend on a
    realistic size of fusion reactor for a ship and realistic propulsion
    methods"*; fusion is the ceiling, `src/lore/the-fusion-ceiling.md`).
    The arithmetic: a drive putting jet power *P* into exhaust at speed
    *v*ₑ gives thrust *F* = 2*P*/*v*ₑ, so a ship of mass *m* accelerates at
    *a* = 2α/*v*ₑ, where α = *P*/*m* is the whole ship's specific power,
    plant, drive and radiators included. Burning for a time *t*, the best
    speed it can reach is of order √(2α*t*). Three drive classes follow.
    - **The continuous drive** (every working Concord hull). A magnetically
      confined plant whose waste heat must leave by radiator (principle 8);
      the radiators cap α at about **1 kW/kg** for a working hull, 10 kW/kg
      at the edge of the possible. At 1 kW/kg: about **35 km/s** after a
      week's burn, **70 km/s** after a month, **250 km/s** after a year (at
      10 kW/kg, about three times each). Acceleration is a few thousandths of
      a g. *So:* in-system cruise is **tens of kilometres a second**, rising
      to a couple of hundred only on long hauls; Earth to Mars is one to two months,
      Earth to Jupiter three to four months. A hull of a few thousand tonnes
      at 1 kW/kg is a few gigawatts of jet power and, at about 1,200 K, some
      twenty thousand square metres of radiator, the size of three playing
      fields: which is why radiators are the most visible thing on a hull.
    - **The pulsed drive** (the arks, `src/lore/the-generation-ark-era.md`).
      Small fusion pellets fired in a magnetic nozzle put their energy
      straight into exhaust rather than into radiators, reaching *v*ₑ
      **about 10,000 km/s**, a thirtieth of light. At a two-hundredth of a g
      for about ten years an ark reaches **about 5% of light**, coasts, and
      spends ten more years slowing. Accelerating and braking total a tenth
      of light, so the mass ratio is e³, **about 20**: an ark leaves
      nineteen parts fuel to one part ship. Four light-years then take about ninety years:
      decades, and generations, as the Currach Fleet's crossing was (`src/lore/celtic-union-of-planets.md`). The
      Concord no longer builds these; the folds and corridors replaced them.
    - **The ascent drive** (`src/lore/ascent-javelins.md`): chemical-cycle, or fusion-thermal on heavy worlds;
      high thrust and low exhaust speed, minutes long. The one place a hull
      feels a full g of thrust.
    *So:* sub-light time dilation is negligible in every class: 250 km/s is
    about 11 seconds a year, and an ark at 5% of light about 11 hours a year
    against home, reconciled like any other offset. No hull in the record
    flies at a large fraction of light.

15. **A shared hull is a weight budget** (Dermot, 2 December 2026, verbatim:
    *"So a multi-species ship might be an engineering challenge to get right
    for everyone"*). With weight spun only (principle 13), a drum gives one
    spin rate and a range of weights: *g* = ω²*r*, so a deck at half the rim's
    radius carries half the rim's weight, and the hub carries none. A drum
    turning at 2 rpm with a 224 m rim gives 1 g at the rim and a Prismeri's
    0.40 g (`species-design.md`, the Prismeri body sheet) about 90 m out. What
    one drum cannot give:
    - **More weight than its rim.** A people from a heavier world than the
      drum's design needs a bigger or faster drum, or lives light.
    - **Every people's spin tolerance.** Below about 2 rpm most humans adapt
      (principle 6); other bodies' inner ears, or their equivalents, set
      other limits, and the fastest-tolerating passenger does not set the
      rate.
    - **One air.** Gas mix, pressure, temperature, humidity and light differ
      by people; each needs its own sealed section, and a water section is
      heavy load on a spun structure.
    - **Its own thrust.** Every passenger feels the same aft tilt during a
      burn, so the burn is set by the least tolerant body aboard.
    *So:* a multi-species hull carries **two or more drums at different rates
    and radii**, their angular momenta cancelling (*I*₁ω₁ = *I*₂ω₂, principle
    7) so the ship still carries none, with low-weight spaces near a hub. The
    Lee-class fits exactly: two short drums amidships, an aquatic corridor,
    and a low-gravity floater chamber (`src/lore/kalypsis-dawn.md`), which
    by this principle sits near a hub. Getting it right for everyone is the
    design brief of principle 9, and why such hulls are few.

16. **How big a spun habitat can be, and how big a complex** (Dermot,
    20 December 2026, verbatim: *"The largest realistic size for an Orbital
    Habitat complex"*, and *"Yes please"* to recording the answer here).
    Derived throughout; nothing here is canon until a page says it. A spun
    ring or drum holds itself together by hoop stress in its hull. A thin
    hoop at rim speed *v* carries stress ρ*v*² whatever its radius, so the
    fastest rim a material survives is *v* = √(σ/ρ), with σ its working
    strength and ρ its density. For 1 g at the rim, *v*² = *g r*, so the
    largest radius is **r = σ / (ρ g)**: strength over density sets it,
    and nothing else. The bare-hoop limit is a hull carrying only itself.
    A habitat's hull also carries its floor, soil, water, air pressure and
    shielding, and keeps a safety margin. Halving the limit once for each of
    those two gives the working figure:

    | Hull material | σ, ρ (working) | Bare-hoop radius | Working radius |
    |---|---|---|---|
    | High-strength steel | 1 GPa, 7,900 kg/m³ | about 13 km | **3 to 4 km** |
    | Carbon-fibre or polymer-fibre composite | 6 to 7 GPa, 1,600 to 1,800 kg/m³ | about 380 to 400 km | **about 100 km** |
    | Carbon-nanotube or graphene composite, in bulk | taken as 50 GPa, 1,300 kg/m³ | about 3,900 km | **about 1,000 km** |

    The steel row is the 1970s O'Neill design, two cylinders 8 km across and
    32 km long. The last row is the McKendree cylinder (460 km radius) and the
    Bishop ring (1,000 km radius, 500 km wide), and assumes a bulk material
    that is not made today. **Ruled 20 December 2026** (`origin: accepted`;
    Dermot, verbatim: *"Allow nanotube hulls by 2826"*): by the record's
    present the nanotube row can be built. What follows from the formula and
    the table:
    - **The record's habitats are far inside the limit.** New London's tori
      (750 m radius), Antariksha's drums (600 m), Ligeia (about 400 m), and
      the majors of the geostationary ring (1.5 to 2 km across) are all
      within the steel row, and well within the composite row that the
      record's *dull matte composite* hulls imply (principle 5, sheets G and
      H). Their size is set by their purpose and their people, not by the
      hull.
    - **A large habitat turns very slowly.** By principle 6, 100 km of radius
      at 1 g is about 0.09 rpm, one turn in about eleven minutes, and 1,000 km
      about 0.03 rpm. Spin tolerance stops mattering above a few kilometres.
    - **Above a few kilometres of radius, a closed habitat has weather.**
      Cloud forms inside, and the far floor overhead fades into air. At the
      top of the nanotube row the roof can go: the Bishop ring holds its air
      with rim walls about 200 km high, by spin weight alone, and is open to
      the sky.
    - **A complex has no size limit of its own.** Each habitat is spun on its
      own, so the hoop limit applies to each one, not to the cluster. A
      complex is many habitats with non-rotating docks, foundries and farms
      among them; principle 7's counter-rotating pairs keep it cheap to
      steer. The geostationary ring of 360 majors is the record's example
      of a complex.
    - **What does limit a complex:** shielding, heat and material. A hull
      that shields its people from cosmic radiation needs several tonnes of
      mass over each square metre, so the mass grows with the floor area,
      and mining small bodies matters more than the alloy. Every watt of
      sunlight and industry leaves as heat, so radiator area grows with the
      complex (principle 8). The end of the line is a star's worth of
      habitats in their own orbits, sharing its light. Low orbit is the wrong
      place for a large complex: drag, debris and tidal stress grow with
      size, so the large ones sit high, at a Lagrange point, or beside the
      small body that feeds them.
    *So:* a habitat a picture or a page shows larger than a few tens of
    kilometres across needs a composite hull and a reason; one larger than
    a few hundred kilometres needs a nanotube hull, allowed by 2826, and a
    better reason, since it is a world-sized work; none is larger than about
    1,000 km in radius; and a complex may be as large as its mining and its
    radiators allow.

---

## Blueprints

Each sheet is what a prompt quotes. Canon figures cite their page; derived
figures follow from the principles and real physics and are his to change.

### A. A generation ark of the Currach era (pre-fold, sublight)

- **Purpose** (canon, `the-generation-ark-era.md`): a sealed sublight hull on a
  crossing of generations; what decided survival was provisioning and the
  durability of the company, not the drive; the Currach Fleet's six all
  arrived.
- **Drive** (derived; principle 14, the pulsed drive): low thrust for
  about ten years, about a two-hundredth of a g, then a long coast, then the same again to slow. Nothing
  about it lights the hull. Thrust weight is never the crew's weight.
- **Weight** (derived): the hull is a **drum spun about its long axis**, the
  axis along the line of travel (principle 7). A working figure: **200 m
  diameter, 3 rpm, about 1 g at the inner wall**; a smaller company might run
  0.49 g at 2.5 rpm on 140 m (*corrected 15 December 2026, from 0.6 g, by
  principle 6's own formula*). Length is what provisioning needs, not what
  weight needs: **one to two kilometres** for a company of thousands with
  farms, stores and a century's spares.
- **Layout** (derived): a non-rotating spine runs the length, carrying the
  drive aft, tankage and shielding forward (the crossing is the radiation
  hazard), and docking at the forward end; the spun drum is the middle
  two-thirds; radiators are fixed to the spine fore and aft of the drum,
  flat panels edge-on to the sun of departure.
- **Surface** (canon by principle 5; `the-tally.md` for the patching): dull,
  patched in many greys, no markings, **no window band**. A few small ports
  at most, and nothing lit from inside that need not be.
- **The Tally's hull** (open): moored by lines and struts to an ice body, it
  cannot spin. Either the company lives in near-weightlessness and has for
  three centuries, or the mooring is at the spin axis and the drum still
  turns. The page is silent; this is his. **Ruled 15 December 2026:** the drum
  turns, with no figure stated (`far-edge-season-treatment.md`, choice 8 (a)).

### B. A Lee-class vessel (the *Kalypsis Dawn*)

- **Purpose** (canon, `kalypsis-dawn.md`): unarmed; carries delegates,
  evacuees and survey teams through environmentally dangerous places; crew of
  forty to sixty; eighteen months' endurance; fold-capable with both
  certificates; several independent reference sets that share no design or
  supply chain; a habitat section built for different biologies, reconfigured
  between missions, with a pressurised aquatic corridor.
- **Shape** (derived): a **spine** with **two short counter-rotating drums**
  amidships (principle 7, so the reference sets sit on a hull with no net
  spin): each about **60 m diameter at 4 rpm for about 0.5 g**, or 90 m at
  3 rpm for 0.45 g (*corrected 15 December 2026, from 0.9 g, which is what a
  90 m radius gives*); one drum carries the mixed-biology habitat including the
  aquatic corridor, the other the ordinary quarters and stores. The reference
  sets sit on the spine, as far apart as the hull allows, in sealed plain
  housings.
- **Fold plant** (derived from `ftl-mechanics.md`): a scaffold generator
  forward of the drums on the spine, and nothing that fires or glows; the
  ship spends its fold time waiting at a staging site.
- **Heat** (derived): radiator panels aft, between the drums and the drive,
  the largest surfaces on the ship.
- **Surface**: dull, unmarked, no glazed nose. Docking at the spine's
  forward end. Length (derived) **250 to 350 m**.

### C. An industrial rendering platform (Hyperfold Yield Combine)

- **Purpose** (canon, `hyperfold-yield-combine.md`): lawful, orderly, intact,
  unremarkable; it ended at Dock Seven, but the picture is the plant working.
- **Shape** (derived): a truss carrying **tank clusters**, **transfer booms**
  and **docking cradles** (canon list), and, because rendering is heat work,
  **radiators larger than everything else combined**, deployed as flat
  fields. A small spun section for the crew, or none if shifts are short.
  No windows, no lights but the docking cradle's, nothing painted.

### D. A single-ring habitat (Greenward, the Guest Ring)

- **Purpose** (canon, `greenward-habitat.md`): one ring, two hundred and forty
  people, high orbit, most of them never going down.
- **Figures** (derived): for 240 people, **a ring 300 to 400 m in diameter at
  2 to 2.5 rpm, 0.7 to 1 g**; a hub with docking; spokes; the ring small and
  exact against the world below (the picture's distance is the clause).
- **The Guest Ring** (canon, `the-guest-ring.md`): built by the Federation for
  non-human occupants; a gallery added by the yard crews, oriented for the
  drithle run. Proportions wrong for a human, nothing strange on purpose.

### E. A Threshold-class boundary station

- **Purpose** (canon, `boundary-zones.md`, `survey-corps-protocol.md`): fixed
  post at a boundary zone; instruments first; a Starwarden's command.
- **Shape** (open): the record gives no shape. A derived default until he
  rules: a non-rotating instrument spine kept still for the boundary work,
  a small spun section for the crew, radiators, and the rack of sealed
  housings the chapters describe. Put as a choice before any picture.

### F. An ascent javelin (surface to orbit)

Added 11 October 2026 for the site's default share card (`hero/home-launch.jpg`),
which showed a Space Shuttle; the 10 October rule names ascent by javelin
(`CLAUDE.md`, *No orbital towers*).

- **Purpose** (canon, `src/lore/ascent-javelins.md`): passengers and cargo
  from surface to a stable parking orbit; the journey down is a landing
  craft's. Standard javelins are chemical-cycle, rated to about 1 g;
  fusion-thermal variants climb heavier worlds.
- **Launch** (canon): *thrown, not taken off*: the craft rides a **launch
  cradle to near-vertical**, fires a hard boost off it, then climbs through
  three regimes: ballistic boost, **air-breathing aerodynamic climb** through
  the middle atmosphere, closed-cycle rocket flight for insertion. Ninety
  seconds of boost, eleven minutes of climb. A spaceport *looks from a
  distance like a missile battery interleaved with a runway*.
- **Shape** (derived): one slender **winged** body, because the middle regime
  is aerodynamic: short swept wings or strakes, a blunt heat-shielded nose,
  air intakes along the underside for the air-breathing climb, the rocket
  nozzles at the tail. **One body, no stack**: no external tank, no strap-on
  boosters, no orbiter riding on anything; the cradle is a ground rail frame
  that stays behind. Length (derived, awaiting him) **40 to 60 m** for a
  passenger javelin.
- **Crew and layout** (Dermot, 11 October 2026, verbatim: *"Ascent Javelin
  would have a pilot, co-pilot and passengers although highly automated"*):
  a **flight deck forward** for a pilot and a co-pilot, and a **passenger
  cabin** behind it. Flight is highly automated: the crew certify, monitor
  and take over when they must; they do not hand-fly the ascent. This
  replaces the first draft's guess of no cockpit.
- **Surface** (principle 5): dull, unmarked, a plain pale thermal skin with
  the honest seams of its panels, no painted name. The flight deck shows as a
  short row of narrow ports at the nose, never a glazed bubble canopy; no
  window band along the cabin, at most a few small passenger ports.
- **What is lit** (real physics): during the boost, the exhaust plume and the
  cloud it raises, which is the one bright thing a launch has; nothing on
  the hull is lit.
- **Not military** (`CLAUDE.md`, the Rangers are not military; and the
  spaceport is civil traffic): the missile resemblance is the page's simile
  and stays one. No markings, no ordnance, no launch vehicle on a truck.

### G. Antariksha (a counter-rotating pair, the Compact's foundry habitat)

Added 14 October 2026 for the lore page's owed illustration (`intake-2026-10-10.md`,
*An Indian habitat*, approved by him 11 October *"Approved as drafted"*). The
page carries more worked figures than any other habitat in the record, so most
of this sheet is canon.

- **Purpose** (canon, `src/lore/antariksha.md`): built to make what can only be
  made where nothing weighs anything; the non-rotating hub is a foundry (drawn
  glass fibre, crystal growth, large lattices) and the habitat around it houses
  the people who run it. High Earth orbit; a Compact member; about 150,000
  residents at a busy city's density.
- **Weight** (canon): **two cylinders, each about 2 km long and 1,200 m
  across**, turning in opposite directions on a common axis, **about 1.2 rpm**
  for Earth-standard weight at the floor, **about 77 m/s** at the floor; about
  fifteen square kilometres of floor between them. The formula checks: 895 /
  1.2² ≈ 620 m, the cylinder's radius within rounding. Below 2 rpm, so
  residents born there need no adaptation, as the page says.
- **Why two** (canon): counter-rotation leaves the pair with no net angular
  momentum, so turning the whole habitat to face the sun costs almost nothing;
  one cylinder of that size would fight every turn like a gyroscope.
  Principle 7's counter-rotating case at habitat scale.
- **Layout** (derived): the two drums lie **end to end on one axis** with the
  **hub between their inner ends**, a shorter non-rotating drum of smaller
  diameter (a working figure: **300 m across, 400 m long**) on bearings to
  both, so the foundry sits at the centre of mass and the weightless work is
  reached from either cylinder without leaving the axis. **Docking** is on the
  hub's rim, in the annular gap between the two drums' end caps, where a craft
  can hold station against something that does not turn. A non-rotating spine
  runs the axis through both drums and stands out as a short stub at each
  end (derived, awaiting him: the page says only that the hub does not rotate).
- **Sun and power** (derived from the canon turning): the axis is kept pointed
  at the sun. The sunward stub carries a flat dark field of collectors; the
  drums are lit from inside and keep a day by their own lighting, which is why
  the hub can work round the clock and the cylinders need no window strips. In
  high orbit the hull is the radiation shield, and a window band would be a
  gap in it (principle 5 and real physics agree here).
- **Heat** (derived, principle 8): a foundry is heat work. Large flat plain
  radiator panels stand out radially from the hub, edge-on to the sun, and
  more sit on the shadow-end stub in the hull's own shadow. They are the most
  visible thing on the habitat after the drums themselves.
- **Surface** (principle 5; the 11 October *well kept* rule): dull matte
  composite in greys, the honest seams of its panels, unmarked, unlit but for a
  few steady points at the docking cradles. Clean and maintained; a kept thing.
- **What a picture shows** (for `images.md`): two enormous plain drums, a
  narrower hub between them with cradles and radiator fins, a stub at each
  end, one with the collector field; the sun lighting it from one side and the
  far side black; Earth a disc behind it, not filling the frame, because the
  orbit is high. A ring, a torus, spokes or a single cylinder fails the sheet;
  so does a window stripe down either drum.

### H. Ligeia (a single ring at full weight, ex-Outer Administration Station Four)

Added 15 October 2026 for the lore page's owed illustration (`images.md` § 5h,
written on Fable with the Titan and Stillwater prompts). The page fixes less
than Antariksha's does, so most of this sheet is derived and his to change;
it is here because step 1 below says to state new derived figures here first.
Stillwater is a surface station on an ice shore, not a hull, and takes no
sheet: principle 5 (dull, unmarked, lit almost nowhere) and the 11 October
*well kept* rule reach it, and its page gives its construction (insulated,
not pressurised; sealed modules; resealed and recorded). Callisto Station
(`images.md` § 5i, written later the same day) takes none for the same
reason: it is dug into the moon's ice, so what shows at the surface is
shielding mounds, sealed hatches and a buoy cradle, and nothing on it spins
or coasts. Its one derived figure, three flat radiator slabs on the ice for
the fusion plant's heat (principle 8), is named in the prompt's entry as a
guess and is his to strike; the buoy keeps the shape the Navigation Corps
page already pictured, a small plain unmarked cylinder.

- **Purpose** (canon, `src/lore/ligeia-habitat.md`): an Imperium
  administrative and patrol post set in high orbit around Titan after 2543
  UCSD, built to **full spin gravity** because its crews rotated in from the
  inner system; handed to Titan's civil government after 2609 UCSD; now the
  seat of the Titan Settlement Authority and the home of the surface crews'
  families, who keep their weight there and rotate down. The record calls it
  a ring. Travel to and from the surface is by ascent javelin and landing
  craft (canon, both pages): nothing joins it to the ground.
- **Weight** (derived): one ring, **about 800 m across at 1.5 rpm for 1 g at
  the rim** (895 / 1.5² ≈ 398 m radius), below the 2 rpm most people adapt
  to, which a habitat raising children needs; a smaller post at 2 rpm on 450
  m would also give a full g and is the alternative. The rim is a deep drum,
  the floor on its inner wall, with no window band, since in orbit the hull
  is the shield.
- **Layout** (derived): a short **non-rotating hub** on the axis with docking
  cradles on its rim, where a craft holds station against something that does
  not turn; **spokes** from hub to rim, a few and plain; the ring alone, no
  second ring and no cylinder.
- **Power and heat** (derived from canon on the Titan page): sunlight at
  Saturn is about a hundredth of Earth's and *there is no solar power worth
  the name*, so the habitat runs on fusion like the stations below and
  carries **no collector field**; its radiators are large flat plain slabs
  standing out from the hub along the axis, the most visible thing after the
  ring (principle 8).
- **Surface** (principle 5; the *well kept* rule): dull matte composite in
  greys, the honest seams of its panels, unmarked, two centuries old and kept;
  nothing lit but a few steady points at the cradles and the small ports a
  home has. Not a warship and not a glossy thing: a civil post built by an
  authoritarian government and lived in by civilians.
- **What a picture shows** (for `images.md`): the ring whole and small
  against Titan's featureless orange globe, the gap between them empty, the
  hub still with its cradles and radiators, hard thin sunlight from one side;
  Saturn, if it appears, far off and with its rings edge-on, since Titan
  orbits in Saturn's ring plane. A tether, a tower, a window band, a second
  ring, a cylinder or a collector field fails the sheet.

### I. A Knarr Line far-edge hauler (Tove Strand's hull, *The Long Leg*)

Added 15 December 2026 for Season 19 (`far-edge-season-treatment.md`, ruled
that day, (a) on all eighteen), which owes this sheet before any chapter or
picture. The design is Fable's (`origin: extension`). Two points of it were
put to Dermot and ruled the same day (*Ruled*, next). Opus has checked the
computed figures, which are numbered at the foot of the sheet with what each
check found. Names, and the figures of the two customs, are marked *chosen,
not ruled*. Nothing here is canon until a chapter or a page carries it.

- **Ruled 15 December 2026** (`origin: accepted`;
  `intake-2026-12-15-next-season.md`, *The hauler, ruled*). Asked *"Do you
  want all three as recommended: one more picture round from a 3D model, the
  longer journey, and the mooring left unexplained?"*, he answered, verbatim,
  *"Yes, all three"*. The picture round is the Ossiri's, not this sheet's.
  - **H1 (a), the longer journey.** The leg is **440 days out and 480 home**,
    and the season runs from 2838 into 2840, in place of the treatment's
    *some months*. Not taken: (b) about seven months each way, at the 10 kW/kg
    edge of the possible; (c) *some months*, with new drive physics.
  - **H2 (a), the mooring left unexplained.** This sheet puts the mooring at
    35 AU. An ark on principle 14's two-hundredth of a g would be about
    650 AU out after two years. The mismatch stays unexplained, because any
    explanation runs through *the fault*. Not taken: (b) settle it now.

- **Purpose** (canon): a Knarr Line hauler *"on the far-edge prospecting
  allocation, out past the last of the Belt's worked claims and back, a leg
  long enough that the crew gives the hull a name before the registry
  does"*; flown in convoy, where its pilot *"brings the convoy in to the
  mooring's standing-off distance"*; the traffic Survey parties ride, *"at
  the Line's ordinary rate, because it is the traffic that goes there"*
  (`tove-strand.md`). The Thing binds *"claim boundaries, convoy safety
  protocols, and the ice-and-ore allocation formula"* and nothing else
  (`knarr-line.md`). How many hulls the convoy has is not on the record and
  is not stated here.
- **The treatment's bearing does not hold** (derived). Its *Figures to
  compute* tried a hundredth and four hundredths of a g and called *some
  months each way* safe. A hundredth of a g held to 45 AU peaks at about
  810 km/s, and four hundredths at about 1,600. The fusion ceiling allows
  *"a few hundred at most on long hauls"* and *"a few thousandths of a g"*
  (`the-fusion-ceiling.md`). Under the ceiling the leg is fourteen to
  sixteen months each way, worked below, and the season runs from 2838 into
  2840. He took the longer leg (H1 (a), above), and the treatment is corrected
  to match.
- **The law of the leg** (derived; principle 14). A drive of jet power *P*
  and exhaust speed *v*ₑ gives thrust 2*P*/*v*ₑ and spends mass at
  thrust/*v*ₑ. So for a hull of mass *m* under acceleration *a*,
  d(1/*m*)/d*t* = *a*²/2*P*, whatever the exhaust speed. Hold *a* steady
  over a leg of length *d*, flown from rest to rest in time *T* with
  turnover at the midpoint: then *a* = 4*d*/*T*², and
  *R* − 1 = 8*d*²/(α₀*T*³), where α₀ = *P*/*m*₀ is jet power per kilogram of
  departure mass and *R* = *m*₀/*m*₁ is departure mass over arrival mass.
  Only the product sets the time: *T* = [8*d*²/(α₀(*R* − 1))]^(1/3).
  **The product is taken from the record's own times and is not chosen
  here.** At α₀(*R* − 1) = 3.5 kW/kg the law gives Earth to Mars (0.5 to
  1.5 AU) in 27 to 56 days and Earth to Jupiter (4.2 to 5.2 AU) in 112 to
  129 days, which are the page's *"one to two months"* and *"three to
  four"*. Every leg below is the Earth to Jupiter figure scaled by distance
  to the power two-thirds: 129 days × (37.3/5.2)^(2/3) = 480 days.
- **Mass** (derived; working figures, his to change). The product is split
  as **1 kW/kg at departure**, the page's working figure, and **a mass
  ratio of 4.5**. Arrival mass **2,000 t**: the hull itself at 1,850 t
  (plant, radiators, rotor, tender, stores) and **150 t of water held as
  reserve** and entered as one. The hold carries that reserve and
  **7,000 t** of water ice for the leg; departure mass **9,000 t**; jet
  power **9 GW**. The reserve feeds what the drive does not: a turnover's
  jets, the top-up of the air and water loops, and the short passages at
  the far edge. So the hull is never dry at either end. The hold is the
  hull's trade. On a
  hauling run it carries ice to market. On the far-edge run the same ice is
  the leg's reaction mass, and one leg spends it. A ratio of 4.5 a leg
  would be about 20 for the round trip (4.5² = 20.25), which is an ark's
  ratio (principle 14). So the ice for the home leg is loaded at the far
  edge, from ice of the Line's own allocation, which is the convoy's work
  there and is why an assayer rides. That ice is taken to lie within a
  few days' flight of the mooring (*chosen*; no distance is given). It is
  never taken from the Tally's
  body, where *"every gram of volatiles mined from the body and returned to
  it"* is on their books (`the-tally.md`). Fusion fuel is small and is
  carried for the whole run: 18 GW of plant heat for 480 days is
  7.5 × 10¹⁷ J, about 2.2 t at 3.4 × 10¹⁴ J/kg. Three things a checker will
  meet, stated here so that none is found later:
  - *The hull as it arrives is 4.5 kW/kg*, between the working figure and
    the edge of the possible. Any hull that makes the page's Earth to
    Jupiter time under steady acceleration arrives at 3.5 × *R*/(*R* − 1)
    kW/kg, so at least 3.5. If the ceiling's kilowatt is read as per
    kilogram of the *arriving* hull, the inbound leg is 480 × 4.5^(1/3) = 792 days, and the page's own
    Jupiter time fails with it.
  - *Peak speed is above principle 14's √(2αt).* That bound is 204 km/s
    after 240 days at 1 kW/kg, and the inbound leg peaks at 269. The bound
    treats the mass as fixed. This hull has shed 64% of its departure mass
    by turnover (9,000 t down to 3,273 t), and 64% of the jet energy spent
    by then is in the hull's motion, so no energy is unaccounted for.
  - *Exhaust speed rises through the leg*, from about 150 km/s at departure
    to about 690 at arrival, because steady acceleration on a lightening
    hull needs less thrust from the same power. Thrust falls from 117 kN to
    26 kN on the inbound leg. Both speeds are far below the old pulsed
    drive's 10,000 km/s.
- **The leg as flown, 2838 to 2840** (the distance *chosen, not ruled*; the
  days derived). The mooring's distance is taken from the Line's side: a
  body of the scattered disc **35 AU from the Sun** in these years, since
  the Tally's page puts it in the scattered disc and a Line run reaches it.
  Knarrheim is taken at **3 AU**, on a circular orbit of 5.20 years
  (0.190° a day). The body is treated as fixed, and no real object is
  meant. A leg is then 32 to 38 AU and 433 to 486 days, by where Knarrheim
  stands. On this run Knarrheim is 40° short of the body's direction at
  cast-off and 140° past it at berthing.

  | | Distance | Days | Acceleration | Peak speed |
  |---|---|---|---|---|
  | Outbound | 32.8 AU | **440** | 0.0136 m/s² (1.38 thousandths of a g) | 258 km/s |
  | At the far edge | | **30** | | |
  | Inbound | 37.3 AU | **480** | 0.0130 m/s² (1.32 thousandths of a g) | 269 km/s |

  The thirty days are *chosen*: the assay, the loading of the home leg's
  ice, and the last days at the standing-off distance, whose length is the
  Tally's to set and is given no figure. The run is 950 days.

  | Event | Day of the run | Working date |
  |---|---|---|
  | Cast off from Knarrheim (E01) | 0 | 2838 UCSD, day 75, Early Spring |
  | *Some forty days out* (E02) | 40 | 2838, day 115, Spring; 0.54 AU out, 47 km/s |
  | Outbound turnover | 220 | 2838, day 295, Autumn |
  | Arrives at the far edge | 440 | 2839, day 150, Late Spring |
  | Leaves the standing-off distance (E03, E04) | 470 | 2839, day 180, Summer |
  | Inbound turnover, the still hour (E06) | 710 | 2840, day 55, Late Winter |
  | Berths at Knarrheim (E07) | 950 | 2840, day 295, Autumn |

  Cast-off on day 75 is *chosen*. Any cast-off up to day 146 of 2838
  berths within 2840 (146 + 950 = 1,096 = 365 + 365 + 366, since 2840 UCSD
  is a leap year), and day 147 berths on the first day of 2841, the year
  the treatment keeps clear of. The season words are a reading of the day
  numbers: the record fixes no day on which one season gives way to the
  next (`src/glossary/ucsd.md`). Left out of the model, each worth a few
  per cent: the Sun's pull (a twentieth of the thrust at the Belt, under a
  two-thousandth at the far end), the two ends' own orbital speeds (about
  17 and 5 km/s against some 520 km/s of velocity change), and the body's
  own motion. The day counts are the flight plan's, held by throttle:
  three per cent in the time is nine per cent in the power.
- **No fold and no corridor shortens it** (canon, and no new reason is
  given). Fold drives *"ran between the Solar System's own worlds long
  before the Tycho Accords"* (`the-generation-ark-era.md`), but a fold
  *"joins particular pairs of regions where an admissible connecting
  geometry exists, never any region to any other"* (`ftl-mechanics.md`),
  and a route and a hull are each certified first (principle 3). No route
  to the scattered disc is on the record, and a hauler carries no scaffold
  generator. A harmonic corridor is found, not laid (its availability is
  *"finite and state-dependent"*), and no page puts one between the Belt
  and the scattered disc. The published sentence that the Survey rides the
  Line's run *"because it is the traffic that goes there"* already says as
  much. If a chapter needs one line of lore, proposed: *no fold route has
  been found that ends in the scattered disc.*
- **Weight** (derived; the figures his to change). Thrust is a slight lean
  aft and nothing more (principle 13), so the company's weight is spun. The
  hull carries **one rotor of two arms** forward, turning about the line
  of travel (principle 7), with a house at the end of each arm: floors
  **60 m from the axis at 3 rpm, 0.60 g** (60 / 99.4), 18.8 m/s at the
  floor. Two houses on long arms give a small company a slow turn for
  little structure, where a drum of that radius would be mostly empty
  floor. The lean is an eighth of a degree (0.013 / 5.9), about 2 mm in
  the metre. The figure is the Line's choice for its own crews. It is not
  a statement about any other hull, and nothing here bears on the Tally's
  drum, which has no figure.
- **Layout** (derived), nose to tail, about **300 m**:
  - the nose: the docking collar, **one lock**, and one **tender** of the
    kind the Line works claims with (`saltvik.md`), kept for the assay
    work. If a craft of the hauler's is used at the standing-off distance,
    it is this one. How the crossing in E03 is made is the chapter's, and
    nothing is said here of the Tally's side of it;
  - the rotor, on a hub with a way up each arm, the weight falling to
    nothing at the hub;
  - the hold, an open frame about 16 m across and 40 m long for 7,150 t of
    ice (7,800 m³), between the people and the plant, where it also
    shields them;
  - the radiators, and aft of them the plant and the drive.

  **The berth house**: the common berth with the galley open to it, **eight
  sleeping berths** off one passage, and the medic's bay, on one floor
  about 5 m by 22 m. Its walls are jacketed in half a metre of the hull's
  own water, about 220 t, the cheapest shield a hauler has. **The work
  house** on the other arm balances it: workshop, assay bench, pantry, and
  the plant for air and water, with water pumped between the two to keep
  the trim. Each is about 300 t. The leg's stores ride in the spine, cold
  and weightless, and come down to the pantry by the week. Air and water
  are closed loops topped up from the hold; food is stowed. **There is no
  bridge** (principle 11): the watch is a person awake and answerable, with
  a slate, and a board on the common berth's wall. Both are matte, still
  and unlit (*What the Record Refuses*). **Ports**: one in the lock and one
  small one in each house. Nothing depends on them, and the windows item
  stays open.
- **Heat, and what is lit** (derived; principle 8). Waste heat is taken as
  equal to jet power, as principle 14's own example implies (20,000 m² at
  1,200 K sheds 4.2 GW from both faces at an emissivity of 0.9). For 9 GW
  that is **42,500 m²**: two flat panels in one plane, each about 200 m by
  106 m, two-thirds of the hull's length and its largest surface by far.
  At 1,200 K a panel glows a dull orange, because it would (real physics),
  so under way the panels are the one lit thing on the hull. They fade
  through the still hour and at berth. Nothing else is lit but a steady
  point at the collar.
- **Surface** (principle 5; the *well kept* rule): dull matte composite in
  greys, the honest seams of its panels, repairs made in kind, unmarked.
  **No painted name.** The saga name is the crew's and is spoken, and the
  registry holds a number.
- **Crew and berths** (*chosen, not ruled*). **Five**, each there for
  people-work (principle 11): the senior pilot, a second pilot, an
  engineer, a medic who also keeps the galley, and an assayer. **A Line
  hull has no master apart from its senior pilot**, who signs for the
  hull, its complement and its stores. That answers the treatment's
  question about Tove Strand, and it is why E07 has her sign for the next
  leg. **The medic's word on rest binds everyone aboard**, the senior
  pilot included, under convoy safety (treatment, fact 5). **Four** is
  what the convoy-safety protocols are taken to require on a leg beyond
  help: two pilots, an engineer and a medic, with the assay certificate
  held by any one of them. The fifth hand is the senior pilot's
  signature. Eight berths: six are filled outbound and seven inbound.
- **The common berth** (derived from the layout; the table *chosen*). The
  one room aboard that holds everyone: a single table that seats eight,
  the galley open along one side, the watch board on the wall, one small
  port. It is the Line's own word for the room (`knarrheim.md`, *"in its
  common berths"*), and it is where the tall stories are told. It is kept
  as the century keeps a lived room: pale matte walls, light with no
  fitting to be seen, and one old thing kept on purpose, a table of real
  wood repaired in kind. The passage to the sleeping berths runs from its
  door, so a voice at the table carries to the far berth.
- **The ship's day** (*chosen, not ruled*). Knarrheim's clock. **A waking
  watch at all times**, six watches of four hours, kept in turn by the
  five hands: it is the oldest rule a convoy has, since the Line's first
  treaty was a collision-prevention treaty (`knarr-line.md`). Besides the
  watch, **eight hours of duties a day**: the galley three, rounds and
  upkeep three, the day's fix and the convoy call one, the medic's round
  one. So the hull sets **32 hand-hours a day** (24 + 8). The machines do
  the machine-work. **No duty is set after the evening meal.** The watch
  alone runs on, and until the berth breaks up it is held at the table,
  under the board. That is how *nobody works after the meal* and E06's
  change of watch both stand: the night watches change while the rest
  sleep. A passenger holds no watch and may sit one out with its keeper.
- **Turnover, and the still hour** (derived; the timing *chosen*). At the
  midpoint the hull must point its drive the other way. A hull with two
  counter-turning drums could swing as it is (principle 7). A hauler has
  one rotor, because it carries no instrument that needs a still hull, and
  one rotor makes the hull a gyroscope: 7.0 × 10⁸ N·m·s of angular
  momentum (two 300 t houses and two 25 t arms at 3 rpm). Physics leaves
  two ways round. The turning rotor can be forced round with the hull,
  for about 5 t of water, but through a 20-minute swing the houses rock
  fore and aft every twenty seconds, by a hundredth of a g on average and two
  hundredths when the swing is fastest, a tilt of one to two degrees, and the
  hub bearing carries the whole torque (1.8 MN·m on average, 3.7 at the
  peak). Or
  the rotor is stopped first, for about 8.4 t. **The Line stops it**
  (*chosen*, as convoy-safety practice, not forced). So turnover is four
  things, and they take an hour:
  1. the drive goes down and the lean goes;
  2. the rotor is braked to rest by steam jets at the houses, in
     **15 minutes**, and weight fades from 0.60 g to nothing (the sideways
     push is 2 thousandths of a g; about 3.9 t of water at 3 km/s);
  3. the hull is swung end for end on its attitude jets in **20 minutes**
     (0.3° a second at most; under half a thousandth of a g anywhere
     aboard; about 0.6 t of water), then **10 minutes** of checks;
  4. the rotor is spun up again in **15 minutes** (another 3.9 t), the
     drive comes up, and the lean returns the same way in the house as
     before.

  About 8.4 t of water in all, from the reserve. For that
  hour there is no weight, no lean and no drive, and nothing aboard should
  be loose or anyone out of place. So the company sits belted at the one
  table that holds them all. That is the custom's practical root. The
  silence is custom and has no other. The convoy cast off together and
  turns over together. A leg is begun at the hour that puts its midpoint
  at the end of an evening meal: the still hour is the first of that
  evening's two free hours, and the watch is held at the table through
  it. This is *when weight comes back* in E06.
- **The margin** (*chosen, not ruled*; the recognition rests on it). The
  senior pilot ships **five for four**, and could say so if asked:
  - *hands*: five where the protocols require four;
  - *stores*: an issue of **2.0 kg a head a day** where the protocol's
    ration is **1.6 kg** (stowed weight, near real long-voyage practice);
  - *hours*: a hand's day is reckoned at eight set hours, so five hands
    are 40 hand-hours a day against the 32 the hull sets. The 8 over are
    the **two free hours after the meal**, for the four who are not
    holding the watch (4 × 2).

  Stores are stowed in the Line's sealed canisters, one head-day to a
  canister at a nominal 2.0 kg (the wall of end-caps in
  `tove-strand.jpg`). The manifest counts canisters and weighs nothing,
  and the galley opens the day's canisters without weighing either. So
  the hull's books hold head-days, the protocol's table holds the ration,
  and the fifth between them is entered nowhere, under any head. Before
  Tare weighs it, nobody aboard can give it to the gram (E04). The
  kilograms below are at the nominal weight; her grams are the chapter's,
  around them. A reserve of
  days is a different thing and is entered: she provisions every leg at
  **500 days**, which covers the longest leg the heading has (486), and
  the days not flown are landed or feed the stay at the far edge.

  **Tove Strand's round figures, the first night out** (E01): *five
  hundred days a leg; a tonne of stores a head; five hands.* They are
  rates, so they carry from the night they are given, outbound, to the leg
  Tare counts.

  **The run's stores**, provisioned once at Knarrheim, since nothing is
  loaded at the mooring: six heads out and seven home, **13,000 kg**.

  | | Stores | Of which ration | Above ration |
  |---|---|---|---|
  | Outbound, 6 heads, 440 days | 5,280 kg | 4,224 kg | 1,056 kg |
  | At the far edge, 6 heads, 30 days | 360 kg | 288 kg | 72 kg |
  | Inbound, 7 heads, 480 days | 6,720 kg | 5,376 kg | 1,344 kg |
  | Landed at Knarrheim, not issued | 640 kg | | |
  | Total loaded | 13,000 kg | 9,888 kg | 2,472 kg |

  That is 6,500 canisters loaded and 6,180 opened. The 640 kg landed is
  the inbound leg's 20 days in hand (280 kg) and what the stay left of
  the outbound leg's 60 (720 kg less 360 kg).

  Leaving the mooring (E04) the hull holds 7,360 kg for a leg whose need at
  ration is 5,376 kg: **1,984 kg over**. Of that, 640 kg is the entered
  reserve of days, and 1,344 kg has no head in any book aboard.

  **The inbound leg, Tare's count beside the round figures** (E07):

  | Line | Round figure | Counted need | Difference | What the difference is |
  |---|---|---|---|---|
  | Days | 500 | 480 | 20 | days in hand, entered as reserve |
  | Stores | 7,000 kg | 5,376 kg | **1,624 kg** | 1,344 kg issued above ration, and 280 kg for the 20 days, landed |
  | Hands' hours | 19,200 (5 × 8 × 480) | 15,360 (32 × 480) | **3,840** | the two hours after the meal, 8 a day |
  | Light and heat | none given | none | **1,440 kWh** | the common berth at its day setting for those hours |

  So her exact count and the round figures differ, with the reserve of
  days set aside, by **1,344 kg of stores, 3,840 hours and 1,440 kWh**: a
  fifth of the stores issued (6,720 kg), a fifth of the hands' hours, and
  what it cost to light and warm the room they were spent in. The count is
  right to the gram and the estimate is a rule, not luck. The light and
  heat line is 1.5 kW for two hours, 3 kWh an evening. That is one part in
  six million of what the drive spends in the same two hours (18 GWh), and
  on a hull throwing away 9 GW of heat it costs nothing anyone would
  notice. It is still a figure with no head. The weight of the margin is
  in the hours. Air is in no line: breathing costs the same wherever
  people sit.
- **Names** (*chosen, not ruled*; each searched in `src/` and
  `story-bible/` on 15 December 2026 as a whole word and by its opening
  letters, first name and surname apart, and found nowhere):
  - the hull's saga name, ***Gudrid***, for the far-travelled woman of
    the Vinland sagas, who went out farther than anyone of her time and
    came home. It carries no part of the recognition (choice 12 (a)).
    `tove-strand.md` is revised to hold it when a chapter gives it
    (choice 16 (a));
  - **Ragnhild Haugland**, medic, who keeps the galley;
  - **Eskil Rønning**, engineer;
  - **Birger Forsberg**, second pilot, a Swedish name, as Saltvik's
    refinery floor speaks it;
  - **Hrafn Einarsson**, assayer, an Icelandic name, as Knarrheim's older
    rings keep it;
  - **Wanjiru Njoroge**, the Survey reader who keeps the reading room on
    Knarrheim.

  The Line's names are conservative ones in its five languages, as *Tove
  Strand* was chosen. Set aside for nearness to names the record holds:
  *Jorunn* (Jorun), *Mattias* (Matthias), *Stellan* (Castellan), *Herdís*
  (the Herdlands) and *Devika* (device).
- **Calla Brede's office** (*chosen, not ruled*). The Corps keeps no
  outreach corps: Calla Brede is a Ranger of the Survey Corps on its
  liaison staff, the office `planetary-liaisons-and-recruiters.md` already
  names (*"Survey Corps liaison staff proper"*), and is that staff's
  outreach imager, who makes the pictures by which the Corps is shown to
  the public and files each through the Archive Branch under the Corps'
  own rule, *"observe under protocol, log with provenance, and claim no
  more than the instrument showed"*. Her garment is then the Survey
  Corps', and her track is not chosen here. Not taken: a desk of the
  Archive Branch itself, and a new specialist corps, which
  `star-rangers-command-hierarchy.md` would allow, since its list of corps
  ends *"and the rest"*.
- **What the sheet keeps shut.** No figure for the Tally's drum or their
  number, nothing of their hull's inside, no name or real identity for the
  body, no length for the standing-off distance, nothing of their side of
  the crossing, and nothing of the ark's own flight to the mooring, which
  runs through *the fault*. That last is now ruled: it stays
  unexplained (H2 (a)).
- **Figures, checked by Opus on 15 December 2026.** All match but one, the
  other way round in item 9, which is corrected. Two passes were made the same
  day. The first recomputed items 1, 3, 4, 6, 7, 8, 10, 11, 12, 13 and 14, and
  in item 9 the angular momentum and the spin-down water. The second, made when
  the ruling was recorded, worked items 2, 5 and 15 and the rest of item 9. The
  check is of the arithmetic. It does not make a *chosen* figure a ruled one:
  1. The law *R* − 1 = 8*d*²/(α₀*T*³), and that 3.5 kW/kg returns the
     page's Mars and Jupiter times.
  2. The treatment's bearing: 810 and 1,600 km/s (813 and 1,624).
  3. The two legs: 32.8 AU in 440 days and 37.3 AU in 480; accelerations
     and peak speeds.
  4. The geometry: 3 AU and 35 AU, 0.190° a day, 40° short at cast-off,
     140° past at berthing, and the range 433 to 486 days.
  5. The dates, the leap year and the cast-off window (day 146). Every row of
     the table holds. Cast-off on day 146 berths on day 366 of 2840, and on
     day 147 it berths on day 1 of 2841. The season words run in the order the
     record's timestamps use.
  6. The mass budget: 2,000 t on arrival (150 t of it reserve), 7,000 t
     for the leg, 9 GW; 3,273 t at turnover; the 64%; exhaust speeds and
     thrusts; 2.2 t of fuel.
  7. The reading of the kilowatt per kilogram (departure mass, not
     arrival mass), and the 792 days of the other reading.
  8. The rotor: 0.60 g, 18.8 m/s, the lean.
  9. Turnover: 7.0 × 10⁸ N·m·s, 3.9 t, 0.6 t, the hour. The 0.6 t takes the
     hull as an even 300 m bar of 3,273 t, with jets at its ends at 3 km/s
     (0.57 t). *Corrected:* the other way round was given as 5.2 t, a hundredth
     of a g and 1.8 MN·m. The last two are averages over the swing. At the
     0.3° a second this sheet gives as the fastest, they are two hundredths of
     a g and 3.7 MN·m. The water is 4.9 t with jets 150 m from the middle, as
     in the 0.6 t, and 5.2 t with jets at 140 m, so *about 5 t*. The Line does
     not turn this way, so nothing else in the sheet moves.
  10. Radiators: 42,500 m².
  11. The stores table, row by row and in total, and the canisters.
  12. The hours: 32 set, 40 shipped, 3,840 on the leg.
  13. Light and heat: 1,440 kWh, and one part in six million.
  14. E02's 0.54 AU and 47 km/s at forty days.
  15. The hold: 7,150 t of ice at 917 kg/m³ is 7,800 m³, and a round frame
      16 m across and 40 m long holds 8,040 m³.

### J. A long-range survey vessel, its landing craft and its field javelin (*The Measure*, Lentane, 2842 UCSD)

Added 16 December 2026 for Season 21 (`first-contact-season-treatment.md`,
*Design and figures owed before E01*), on Dermot's word of that day, verbatim
*"Yes, design now"*. The design is Fable's and every point of it is
`origin: extension`, except where a choice is named. **Six choices from this
sheet and from `contact-design.md`, section 6, were RULED the same day, (a)
on each** (his *"All as recommended"*; `intake-2026-12-16-measure-design.md`,
#2895), and the points they touch are marked *choice N* below. Opus has
redone the arithmetic and it agrees. The javelin's size is provisional. Each
figure is marked
*canon* (a page states it), *derived* (it follows from the pages or from
physics, with the working in the intake's tables), *assumed* (a value the
record does not fix, taken so that the arithmetic can run) or *chosen*.
Nothing here is canon until a chapter carries it. No name is coined: the
vessel is *the vessel* until the drafts name it.
*Note, 17 December 2026 (Fable).* S21E01C01 names it the
*Long Baseline*, ruled the same day
(`intake-2026-12-17-s21e01.md`, choice 2 (a); #2909).

- **What the published record holds, and all of it** (canon,
  `src/lore/ascent-javelins.md`; searched on `origin/main`, 16 December 2026).
  No chapter names a javelin or a landing craft, and that page is where
  the record describes them. The pages for Titan, Ligeia, Lúnasa and the
  fusion ceiling mention them in a line or two each, and three chapters
  written before the rule still say *shuttle*, which stands as written
  (S01E03C04, S02E13C01, S06E00C01). A javelin *"rides a launch cradle to near-vertical, fires a hard
  boost"* and passes through *"ballistic boost off the cradle, air-breathing
  aerodynamic climb through the middle atmosphere, and closed-cycle rocket
  flight for orbital insertion"*. A landing craft comes down *"as an unpowered
  glide with terminal powered braking onto the runway"*. *"The two are never
  the same vehicle, though each can carry the other"*. *"A pilot holds one or
  the other far more often than both."* The crew is *"a pilot and a co-pilot"*
  who *"certify the craft, watch the climb and take over if anything departs
  from it"*. A port needs *"propellant made and stored on site, certified
  crews, and launches held for weather"*, and *"no javelin ascends through
  weather its certification excludes"*. Titan's page gives the light-world
  case in words only: *"a short, cheap climb"*. Of survey vessels the pages
  give no design. They fold and they descend to worlds (`tsittak.md`,
  `ollune.md`); one carries *"the planetary survey crew of a Survey
  vessel"*, *"under a Field Officer"* (`elsha-rootkin.md`); a *"routine
  fold-adjacent mapping pass"* found Saltmere (`planets/saltmere.md`); and
  *Patience First* was *"a modified survey vessel"* with six aboard
  (`src/timeline/2714-patience-first-departs.md`). The seed is *"the made mind of a
  long-range survey vessel"* (`intake-2026-12-08-character-seeds-corps.md`).
- **Purpose** (derived from the treatment). A Survey Corps hull that carries
  one contact party along one drift route, keeps a parking orbit for a
  season, and folds home inside the route certificate's interval. It is
  unarmed, as Ranger hulls on the record are (`kalypsis-dawn.md`).
- **Complement** (*choice 3, ruled (a)*; principle 11): **four people and
  the made mind**. All four go down, and the hull keeps its orbit under
  Quillon for the season. Keeping a parked hull is machine-work. The
  people-work is on the ground, and the treatment puts the vessel on the page
  *"only as Quillon's voice"*. It rests on one thing this sheet could not
  check: whether the record's made-mind lore lets a mind keep a hull with
  nobody aboard. The pages read for this neither allow nor refuse it, and his ruling
  settles it for this vessel.
- **The hull** (derived from principles 2, 7, 8, 13 and 14; the figures
  *chosen* and his to change). A spine about 150 m long. Forward, a docking
  collar and one cargo lock that takes the javelin. Then **one rotor of two
  arms**, as sheet I has, with a house on each arm: floors **40 m from the
  axis at 3.7 rpm for 0.61 g** (40 × 3.7² / 895), which is Lentane's weight,
  so that the party arrives already walking in it. A survey vessel points
  instruments, so the rotor is braked to rest while it surveys from orbit, as
  the Line brakes its rotor at turnover. Then the scaffold generator, the
  radiators (the largest surfaces) and the drive aft. The vessel has no
  bridge: the watch is a person with a slate. The surface is dull, unmarked
  and unlit, with no window band.
- **Where it waits** (derived; the altitude *chosen*). A parking orbit
  **350 km** up: 4,954 m/s, once round in 103 minutes. Lentane's air thins
  more slowly with height than Earth's (a scale height of 12 to 14 km against
  7 to 8, at the assumed temperature and mix), so it reaches the thinness of
  Earth's 100 km at about 165 km and of Earth's 200 km at about 240 km. A
  hull at 350 km is clear of it. An orbit that keeps station over one place
  would be 28,300 km up, and it serves a camp only at a low latitude. The
  camp's latitude is not given, so how Quillon's voice reaches the camp
  between passes is left to the drafts and no relay is designed here.
  *Note, 17 December 2026 (Fable; ruled the same day, #2912, `origin: accepted`).* S21E02C01
  sets six relays in two polar rings of three at the thirty-hour height,
  set before the descent, with the pass and the cover worked
  (`intake-2026-12-17-s21e02.md`, choice 1). Their mass and
  their return to the hull are not in the loop below.
  *Note, 17 December 2026 (Fable; ruled the same day, #2915, `origin: accepted`,
  choice 5 of `intake-2026-12-17-s21e03.md`).* Settled with S21E03C01: the
  six relays ride the spine forward, between the cargo lock and the rotor.
  Each flies itself out and home on storable propellant, about 0.85 t
  fuelled at the most and 80 kg dry (both *assumed*), 5.1 t in all going
  out. They never land, so the javelin's loop below is unchanged, and the
  sheet gives the hull no loop of its own to redo. They are home inside the
  one day the hull takes to leave orbit: 23.2 hours at the worst case of
  24, less where the plan calls the unneeded ones in early and sets the
  hour of the throw to suit. The cover sum was redone by a second method
  and agrees (never under 13 degrees; at most two relays; at most 0.39 s).
  The return is argued, not simulated; Opus added it up again and agrees.
- **The landing craft** (derived; masses *chosen*). A folding glider: a
  keel frame, a heat shield, wings that fold, and braking engines. It carries
  the javelin mated along its back, with the camp's kit in the javelin's own
  bay. Lentane has no runway, so the page's *terminal powered braking* does
  more of the work here: the craft glides, flares and brakes to a stand on
  skids on open rock. In Lentane's air the same wing must fly about 1.4 times
  as fast as on Earth to carry the same mass (√(0.596 / 0.30); the design's
  own figure). Folded, it goes up in the javelin's bay as cargo. It lands
  **about 29 t**: itself 5.0, the javelin dry 9.0, hydrogen 9.0, the camp
  4.6, the party 0.4, and about a twentieth more as braking propellant
  (150 m/s of braking at an exhaust speed of 3 km/s).
- **The field javelin** (derived; masses and lengths *chosen*). One winged
  body about **30 m** long and 3.4 m across: flight deck forward for a pilot
  and a co-pilot, two seats behind them for the rest of the party (the
  page's *"with the passengers behind them"*), a bay of about 55 m³, an
  oxygen tank of 30 m³, a hydrogen tank of about 120 m³, intakes under the body, nozzles at the tail. It burns
  hydrogen in oxygen, so its exhaust is water. Sheet F's javelin is a
  passenger craft of 40 to 60 m at a port, and this one is the smallest that
  closes the loop below.
- **The carried cradle** (derived, and it departs from sheet F). Sheet F
  says the cradle *"is a ground rail frame that stays behind"*. That is a
  port's cradle. On Lentane the treatment has *"Nothing of the party's
  stays"*, and Nakagawa's doctrine is *"nothing on the surface that the
  planet would keep"* (`nakagawa.md`). So a field javelin carries its cradle:
  a frame hinged under the body that sets its feet on the rock and raises the
  craft to near-vertical. The craft is thrown off the rock on it, and the
  frame folds into the body in the first seconds of the climb, as an
  undercarriage does. The published sentence holds as written: the craft
  *"rides a launch cradle to near-vertical, fires a hard boost"*. One
  consequence is stated and not smoothed over: the boost heats the rock under
  the cradle and may flake it. It leaves no soot, since the exhaust is steam.
  Whether a flaked rock is a thing left is Nakagawa's to enter, as the row of
  stones was on Fliade.
- **The mass loop** (*chosen* masses; the sums *derived*). What the landing
  craft brings down, the javelin takes up, less what was eaten and breathed.

  | Carried to orbit by the javelin | t |
  |---|---|
  | The javelin, dry, with its cradle | 9.0 |
  | The landing craft, folded | 5.0 |
  | The camp: field core 1.5 (*assumed*), air plant 0.8, shelter 0.5, instruments and masts 0.5, the rest 0.7 | 4.0 |
  | Four people and what they wear | 0.4 |
  | Propellant in hand at the orbit | 0.6 |
  | **Mass at the parking orbit** | **19.0** |

  The camp is 4.6 t going down and 4.0 t going up. The difference is the
  food: four people for 75 standard days at 2.0 kg a day is 600 kg.
- **The climb on Lentane** (derived; the losses *assumed*).

  | | Lentane | Earth, for comparison |
  |---|---|---|
  | Surface gravity | 5.84 m/s² | 9.81 m/s² |
  | Parking orbit, altitude and speed | 350 km, 4,954 m/s | 200 km, 7,788 m/s |
  | Speed the climb must supply, no losses | 5,330 m/s | 8,031 m/s |
  | Gravity and drag losses (*assumed*) | about 970 m/s | about 1,370 m/s |
  | **Total** | **about 6,300 m/s** | about 9,400 m/s |
  | Mass ratio, rocket all the way, exhaust at 4,400 m/s | e^(6,300/4,400) = **4.19** | e^(9,400/4,400) = 8.47 |
  | Mass ratio with an air-breathing climb worth 1,350 m/s | **3.25** | 6.58 |

  The air-breathing figure takes 1,350 m/s of the climb at an effective
  exhaust speed of 24,500 m/s (*assumed*, from real air-breathing engines).
  At 3.25 the javelin leaves the rock at **61.8 t**: 19.0 t and **42.8 t of
  propellant**. The air-breathing leg burns hydrogen alone, about 2.9 t of
  it. The rest, 39.9 t, is burnt at six to one. So the tanks hold **34.2 t
  of oxygen and 8.6 t of hydrogen**.
- **Does an air-breathing climb work there?** (derived). **Yes, and the
  javelin does not need it.** Lentane's air at the ground holds 0.09
  atmospheres of oxygen. That is 43% of the oxygen in Earth's sea-level air,
  as much as Earth's air holds at about 6,600 m, and air-breathing engines
  work on Earth far above that. The air also thins more slowly, so the
  breathable corridor is deeper: oxygen as thin as Earth's at 25 km is found
  at about 31 to 35 km. With oxygen three tenths of the air, each kilogram
  swallowed carries more oxygen and less ballast than Earth's. So the middle
  regime works. But a rocket alone reaches orbit here at a mass ratio of
  4.19, which a single body can build, where Earth asks 8.47, which is why a
  standard javelin breathes air at all. The middle regime saves about three
  tenths of the propellant (42.8 t against 60.5 t). On Lentane that is
  17.7 t less oxygen to make (34.2 t against 51.9 t). The rest of Lentane's air and its temperature
  are not established, so these are good to a few tenths, as the design says
  of its own flight figures.
- **The throw, in time** (derived by proportion from the page; the takeover
  speed *chosen*). The page gives the standard climb as *"ninety seconds of
  being sat on by the planet, eleven minutes of steep climbing flight"*, and
  says a rail's sled leaves the track *"at a little under the speed of
  sound"*, replacing the boost. So the boost is taken as ending at about
  300 m/s. On Earth that is a mean gain of 3.3 m/s² over ninety seconds, felt
  as 13.1 m/s², a third more than a person's weight. The same push on Lentane
  gains 7.3 m/s² and ends in **about forty seconds**, 6 km up. The climb that
  follows, at the standard javelin's mean gain, takes **about seven
  minutes**. The thrust is about 810 kN on a craft that weighs 360 kN there.
  This is Titan's *"short, cheap climb"* in figures, and it leaves the page's
  ninety seconds and eleven minutes as the Earth-gravity case they describe.
- **What a port needs, answered for open rock** (derived from the rail
  paragraph's list).
  1. *Propellant made and stored on site* (*choice 5, ruled (a)*): the
     javelin comes down dry of oxygen and carries its hydrogen. An air plant
     at the cradle takes oxygen from Lentane's own air, where it is three
     tenths of every breath, and fills the javelin's tank over about fifty
     standard days: 684 kg a day, about 43 kW at 1.5 kWh a kilogram
     (*assumed*). The same plant makes the shelter's air and fills the masks'
     bottles (`contact-design.md`, section 6). It is why the landing craft
     sets down 29 t and not 65 t. The hydrogen is brought either way and is
     kept cold on the rock for the season, which the plant's power covers.
  2. *Power.* About 60 kW, day and night. It cannot be taken as sunlight,
     because nothing of the star is ruled. The fusion-ceiling page shows *"a
     plain grey fusion core box"* at a young settlement and speaks of
     *"imported cores"*. A field core of that kind, in a small size, is
     taken here at 1.5 t. **No page gives a core's size or mass, so this is
     the least supported figure on the sheet.**
  3. *Certified crews* (*choice 4, ruled (a)*). Three flight seats and four people. The
     track is the record's own: Karla Wender flew a fold as a Senior *"on the
     piloting and navigation track"* (S01E00C09). **Vantry holds
     the ascent rating and is the javelin's pilot**, which is why its checks
     are hers. **Nakagawa holds the descent rating and flew the party down**,
     a survey lead's rating for unprepared ground, by someone who *"reads the
     ground"* (`nakagawa.md`). Each sits second to the other: Vantry beside
     Nakagawa going down, Nakagawa as the javelin's co-pilot going up, on a
     second-seat endorsement that is less than the rating. The endorsement is
     new. It puts the two viewpoints of E01 and of E07C02 on the flight deck
     both times.
  4. *Launches held for weather.* A field javelin is held for the weather its
     certificate excludes, like any other. The six days Vantry keeps between
     the last fold and the certificate's day are where a hold would come
     from, so the *"days in hand"* have a published reason to exist. The
     season never draws on them.
- **The erect check, and how often the cradle is raised** (the requirement
  and the custom both *chosen*; the second lines of E03, E04 and E05 rest on
  them). A javelin lying on open rock is held ready to fly only while its
  pilot has raised it on its cradle, held it, and passed it standing: the
  load path through the cradle, the engines' swing, and the alignment of its
  guidance to the turning of the world, which takes hours and is done
  upright. Between checks it lies flat, because the open rock at a stand's
  break is where steady wind begins (`species-design.md`, *The world*,
  point 12), and because a thing lying low is the lighter presence.
  - *The certificate's requirement:* an erect check within the **240 hours**
    before a flight, and on the day of the flight.
  - *Vantry's own interval:* **120 hours**, half of what is asked. A hundred
    and twenty hours is four of Lentane's days, so the cradle rises on ground
    days 4, 8, 12 and every fourth day to 40: ten times.
  - *A check takes most of the light:* raised in the morning, held for
    about six hours, lowered before dusk. Nothing is fired.
  - *After E05* she keeps the certificate's interval and no more: ground day
    48, then the raising for the saying on day 55 (E07C01), which counts,
    then the day of the throw. The custom was hers and so was the cost,
    which is her half of *"the rate is partly the party's"*.
- **Where the cradle stands** (derived; the limit *chosen*). **Not at the
  camp.** The treatment says the javelin *"lies on its cradle at the camp"*.
  It cannot, read literally: the way ends forty paces from the camp, and
  E07C02 puts one of the people at the nearest pole when the javelin goes.
  The cradle stands **2.0 km** behind the shelter, away from the stand.
  `contact-design.md`, section 6, has the three distances and the table.
- **What is lit** (principle 5; real physics). Nothing on the hull, the
  craft or the cradle. At the throw, the plume and the steam it raises.
- **What this sheet keeps shut.** The star, the orbit, the year, any moon,
  and where the fold's far staging site lies. The passage between that site
  and Lentane is given as a count of days and as nothing else
  (`intake-2026-12-16-measure-design.md`, *The certificate and the dates*).

### K. A one-crew sublight survey vessel (*A Half Abroad*, the basin world, 4172 to 4275 UCSD)

Added 23 December 2026 for Season 22 (`fifth-millennium-season-treatment.md`,
*Owed before Episode 1*, point 1), on Dermot's word of that day, verbatim
*"Start now"*. The design is Fable's and every point is `origin: extension`
of the pulsed-drive figures on `src/lore/the-fusion-ceiling.md` and of
principles 6, 7, 11, 13 and 14, except **how it gets home, which is choice 1
of `design-2026-12-23-half-abroad.md`, RULED (a) on 23 December 2026**. Each figure is marked
*canon*, *derived*, *assumed* or *chosen*. **Opus has
recomputed the sums, and they agree** (`design-2026-12-23-half-abroad.md`, *Opus review*).
Nothing is canon until a chapter carries it. The vessel is not named, stays
in orbit and is never on the page. This sheet belongs to 4275, and no
first-cycle page learns of it.

- **Not an ark** (derived from the treatment's settled line). One crew of
  about forty set out and the same crew arrived. It carries no generations,
  no farms for thousands and no company to outlast. What it shares with
  sheet A is the drive.
- **The drive** (canon figures; the sums derived). Pellets fired in a
  magnetic nozzle, exhaust at a thirtieth of light, a two-hundredth of a g
  for ten years to a twentieth of light, a coast, and ten years to brake.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | Speed gained in ten years | 0.005 × 9.807 m/s² × 3.156 × 10⁸ s | 15,480 km/s, 0.0516 of light | derived |
  | Mass ratio, one leg | e^(0.05 ÷ 0.0333) = e^1.5 | 4.48 | derived |
  | Mass ratio, out and stopped | e³ | 20.1: nineteen parts fuel to one | canon, checked |
  | Arrival mass | wheel 9,000 t; spine, drive, tanks and radiators 4,000; landing craft, javelins and tenders 1,200; fuel works 1,500; spares 300 | **16,000 t** | chosen |
  | Departure mass | 16,000 × 20.09 | 321,400 t | derived |
  | Fuel, one way | 321,400 − 16,000 | **305,400 t** | derived |
  | Burnt speeding up, and braking | 321,400 − 71,700; 71,700 − 16,000 | 249,700 t; 55,700 t | derived |
  | Thrust at departure | 3.214 × 10⁸ kg × 0.049 m/s² | 1.58 × 10⁷ N | derived |
  | Jet power at departure | ½ × 1.58 × 10⁷ × 9.99 × 10⁶ | 7.9 × 10¹³ W | derived |
  | Tank volume | 305,400 t ÷ 0.092 t/m³ (frozen hydrogen, assumed) | 3.3 million m³: a stack 90 m across and 520 m long | derived |

  The jet power is 245 kW for each kilogram of ship. Principle 14 caps a
  *continuous* drive at 1 to 10 kW/kg because its heat leaves by radiator.
  The published page gives the arks *"a different drive on the same
  ceiling"*, whose energy goes *"straight into the exhaust"*, and this
  sheet takes that as written. **Flagged for Opus,** as a figure the page
  implies and does not state.
- **A tenth of light is not available** (derived; it settles the treatment's
  first clash). On this exhaust a tenth needs e⁶, about four hundred parts
  to one. The longevity and regions intakes used a tenth as *"arithmetic,
  not a ruling on speed"*. This vessel cruised at a twentieth.
- **The wheel and its weight** (principle 6; the size chosen). The drum is
  so short that it is a wheel: floors **110 m from the axis**, two decks,
  12 m wide, 691 m round, about 16,600 m² of floor for forty people and
  what feeds them. It spins about the line of travel (principle 7). It ran
  at **2.85 rpm for 1.00 g** (110 × 2.85² ÷ 895) for most of the crossing
  and was brought to **3.0 rpm for 1.11 g** (110 × 3.0² ÷ 895), the basin
  world's weight, in the last years, so that the crew arrived walking in
  it. Three rpm is the ark's own working figure (sheet A). Thrust weight
  was a slight lean aft for twenty of the ninety years and nothing since.
  The air aboard is at 1.00 bar.
- **The layout** (derived, as sheet A). A spine that does not turn: the
  tank stack forward, with the stores and water packed round the wheel's
  decks as its shielding; the wheel; the radiators; the nozzle aft. It left
  about 800 m long and mostly tank. Dull, unmarked and unlit, with no
  window band. Its mind keeps it (treatment, choice 11 (a)), and nothing is
  said here of that mind.
- **Where it waits** (chosen). A high orbit of the basin world, clear of
  its air. No height is given, because no page will show it.
- **How it gets home** (*choice 1, RULED (a), 23 December 2026*). The
  outward nineteen parts were all burnt in arriving, and the way home needs
  the same again. Carrying both would have meant 403 parts to one at
  departure. So the return fuel is made at the far end, from ice, by works
  the vessel carried.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | What a pellet is | one part deuterium, burnt; three parts ordinary hydrogen, thrown | 1 : 3, the leanest that closes | assumed; the page does not say |
  | Energy the exhaust needs | ½ × (9.99 × 10⁶ m/s)² | 5.0 × 10¹³ J/kg | derived |
  | Energy in deuterium burnt through | | 3.45 × 10¹⁴ J/kg | assumed |
  | Share that must reach the exhaust | 5.0 ÷ (34.5 ÷ 4) | 58%, against about 62% of a full deuterium burn that is not carried off by neutrons (from memory) | derived; the 62% assumed |
  | Deuterium for the return | 305,400 ÷ 4 | 76,350 t | derived |
  | Deuterium in a tonne of water | 2 × 1.56 × 10⁻⁴ × 2.014 ÷ 18.015 | 34.9 g (Earth's ratio, assumed) | derived |
  | Water passed | 76,350 t ÷ 34.9 g/t | 2.19 × 10⁹ t: 2.4 km³ of ice, a block 1.34 km on a side | derived |
  | Rate, over eleven years | 2.19 × 10⁹ t ÷ (11 × 3.156 × 10⁷ s) | 6.3 t a second | derived |
  | Ordinary hydrogen | 229,050 t ÷ 0.112 | from 2.0 million t of the same water | derived |
  | If a pellet were all deuterium | 305,400 t ÷ 34.9 g/t | 8.8 km³ of water, 9.5 km³ of ice, 25 t a second | derived |

  The ice is a small body beyond the star's snow line (assumed to exist; it
  is not named, placed or described). The tank stack was left there in 4263
  with the works, which are machines and are tended from the vessel. The
  tanks were full in 4274 (chosen). **When the vessel leaves is not fixed
  by the fuel and is not a date in the season,** which has no deadline. To
  go, it leaves orbit, mates with the stack and burns for ten years.
  **So the ice taken is between 2.4 and 9.5 km³,** by what a pellet is.
  With ice as rich in deuterium as that of long-period comets, about twice
  Earth's ratio, it is half that: 1.2 to 4.8 km³ (Opus, 23 December 2026).
  **The weakest figure on this sheet** is the works: whether 1,500 t of
  plant can pass 6 to 25 tonnes of meltwater a second and take the
  deuterium from it was not worked. For Opus.
- **Down and up** (canon, `src/lore/ascent-javelins.md`: never the same
  vehicle). Down by a folding glider with braking engines, as sheet J. Up
  by a field javelin that comes down on the glider's back with its
  propellant aboard, so that nothing is made on the ground. The hydrogen
  and oxygen are from the ice works.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | Speed of a low orbit | √(10.93 × 6.881 × 10⁶) | 8.67 km/s, against Lentane's 4.95 | derived |
  | Climb, with losses | 8.67 + about 1.3 | 10.0 km/s | assumed |
  | Mass ratio, rocket alone | e^(10.0 ÷ 4.4) | 9.7 | derived |
  | A javelin of 14 t with six aboard | 14 × 9.7 | 136 t at the throw | derived; an upper bound, since the air-breathing leg is not credited |

  The glider then lands about 170 t (136, a glider of 25 assumed, and a
  twentieth more for braking), against sheet J's 29. It is not sized. For
  Opus. A climb is costly, so it is rare and has no schedule (chosen).
  People go up by need, six to a javelin, and nobody is made to. The
  eldest and the physician have been down since the first landing in
  4262. The master comes down by turn. **No craft flies in the season.**
  A person going up spends a day in the pressure shelter first
  (`contact-design.md`, section 7). The landing ground is bare rock 3 km
  from the camp, and a throw leaves steam and a heated rock.
- **What is lit.** Nothing, but the plume of a throw.
- **What this sheet keeps shut.** The vessel's name and mind, its builders,
  the corps that sent it, the other bodies of the basin world's system, and
  the relay star (`design-2026-12-23-half-abroad.md`, section 8).

### L. A modified habitat supply hauler (the *Constant Margin*, Eden, 2712 UCSD)

Added 26 December 2026 under Dermot's standing direction of 15 December
2026, verbatim *"add new characters, locations, lore, chapters, seasons and
episodes when Fable has spare capacity"*, for the lore page
`src/lore/constant-margin.md` of the same day
(`intake-2026-12-26-constant-margin.md`). The design is Fable's (Fable 5.2).
Every designed point is `origin: extension` and is *chosen, not ruled*: his
to amend. Each figure is marked *canon*, *derived*, *assumed* or *chosen*.
**Opus has not yet checked the sums.** They are numbered at the foot, each
with its working. Nothing here is canon until a page carries it, and the
lore page carries none of this sheet's chosen figures. No picture is made
from it. `beatrix-kilbride.jpg` stays as filed, with no ship in frame.

- **What the record gives** (canon). A *"modified cargo hauler"* with *"a
  crew of three"*, flown out of Eden in 2712 UCSD *"without Military Space
  Command authorisation"* (S00E01C01, `canon_facts`). It *"traversed the
  route ... and returned with navigational data proving the corridor led to
  a point approximately 1.4 light-years outside the Solar System"*
  (`eden-space-habitat.md`). The hours of modification were *"listed under
  all three"* names on the manifest, and the captain *"had overseen every
  hour"* (S00E01C01). A *modification record* was in the Safety Corps' file
  in 2723 with the log and the flight plan (S00E06C01). The hull lay at an
  airlock of Eden's docking ring (the airlock is the ring's, as `images.md`
  reads it). It had an *"aft compartment"* that Renner *"sealed and
  cross-checked twice"*, and *"drift-corridor telemetry"* that Dez ran
  three times before the threshold (S00E01C01, S00E06C01). The log
  is in the captain's own hand (*"her own hand, eleven years younger"*,
  S00E06C01). The record gives no class, size, mass, drive, builder,
  registry or trade, and no picture: `images.md` says of her portrait,
  *"The record describes the hauler only as modified; the hatch and the
  ring carry it."*
- **Three places, kept apart** (canon wording; S00E06C01, `canon_facts`).
  *The threshold* is where the corridor closes round a hull, on the Eden
  side. *The confirmed transit point* is where the hauler turned, about 1.4
  light-years out, and is the far limit of the certified profile. *The
  terminus* is past that. Nothing at it has been measured, and this hull
  did not go to it. The sheet uses the three words in those senses only.
  Two published lines use them otherwise, and are recorded as a seam in the
  intake.
- **Not a fold-capable hull** (a reading of canon, and one derivation).
  Principle 2 says a fold-capable hull carries a scaffold generator. This
  hull is taken to have carried none, because the route is read as asking
  none. `lagrange-fold-points.md` says of quiet-zone tunnels that the
  result is *"a stable, naturally-occurring tunnel, no engineering and no
  scaffold generation required"*, and calls their condition *"the same
  rare condition documented at the Eden Passage"*. That the sentence
  covers the Eden Passage as well is this sheet's reading, and no page
  says it of the Passage in so many words. Pitch's model is for *"entering
  and traversing the route using modified Eden hardware"*
  (`eden-space-habitat.md`). *So:* the modification is
  instruments, sealing and endurance. The drive was not touched, and this
  sheet says nothing of how a route is entered.
- **The trade** (*chosen*). The hull is taken as one of the haulers on
  Eden's own supply run, from near-Earth space to the Earth–Sun L2 region,
  *"about 1.5 million kilometres beyond Earth"* (canon,
  `eden-space-habitat.md`), where *"supply lines were steady and traffic
  was thin"*. The record says only that its captain was *"a cargo captain
  who had watched Eden's compliance apparatus for three years"*. No port at
  the Earth end is named, and whose hull it was is not chosen.
- **The run** (derived; the acceleration *chosen*). A continuous drive
  (principle 14) held at **0.030 m/s²**, 3.06 thousandths of a g, which is
  the page's *"a few thousandths of a g"*. From rest to rest with turnover
  at the midpoint, a leg of length *d* takes *T* = 2√(*d*/*a*):

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | The leg | Eden's distance from Earth | 1.5 × 10⁹ m | canon |
  | Time | 2 × √(1.5 × 10⁹ ÷ 0.030) | 447,214 s: **5.18 days**, 124 hours | derived |
  | Peak speed, at turnover | 0.030 × 447,214 ÷ 2 | 6.71 km/s | derived |

  A round trip is about ten and a half days under way. A run this short
  has no still hour to speak of: the hull carries no rotor (*Weight*,
  below), so turnover is a swing on the attitude jets.
- **The law, and the mass** (derived; the masses *chosen*). Sheet I's law,
  d(1/*m*)/d*t* = *a*²/2*P*, gives over one leg 1/*m*₁ − 1/*m*₀ =
  *a*²*T*/2*P*. Jet power is **1.2 GW**: the page's working figure of
  1 kW/kg, taken per kilogram of laden departure mass, as sheet I reads it.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | *a*²*T*/2*P* | 0.030² × 447,214 ÷ (2 × 1.2 × 10⁹) | 1.677 × 10⁻⁷ per kg | derived |
  | The hull light | plant and drive 250 t; radiators 60; spine, tank frame and tanks 190; crew module and aft compartment 40; reserve water 60 | **600 t** | chosen |
  | Leaving Eden for home | 1 ÷ (1/600,000 − 1.677 × 10⁻⁷) | 667.1 t, so 67.1 t of water for the leg home | derived |
  | Leaving for Eden, laden | | **1,200 t** | chosen |
  | Arriving at Eden | 1 ÷ (1/1,200,000 + 1.677 × 10⁻⁷) | 999.0 t, so 201.0 t of water for the leg out | derived |
  | Cargo landed | 999.0 − 667.1 | **331.8 t** | derived |
  | Water for the round trip | 201.0 + 67.1 | 268.2 t | derived |
  | Check | 600 + 67.1 + 331.8 + 201.0 | 1,199.9 t (1,200 before rounding) | derived |

  Water is the reaction mass, as on sheet I. Fusion fuel is small: the
  plant's heat is twice the jet power (waste heat is taken as equal to jet
  power, sheet I's convention), so one leg burns 2.4 × 10⁹ W × 447,214 s =
  1.07 × 10¹⁵ J, which is **3.2 kg** at 3.4 × 10¹⁴ J/kg. Two things a
  checker will meet:
  - *The hull light is 2 kW/kg* (1.2 GW ÷ 600 t), between the working
    figure and the edge of the possible, as sheet I's hull is on arrival.
  - *This hull flies far below sheet I's product.* Sheet I takes
    α₀(*R* − 1) = 3.5 kW/kg from the page's Mars and Jupiter times. Here
    α₀(*R* − 1) = 1 kW/kg × 0.2012 = 0.20 kW/kg. At 3.5 kW/kg the same leg
    would take (8*d*²/3,500)^(1/3) = 172,611 s, 2.00 days, at 4*d*/*T*² =
    0.201 m/s², which is 20.5 thousandths of a g and not *"a few
    thousandths"*. Over a distance this short the page's words bind before
    the product does, and the sheet follows the words.
- **Drive and thrust** (derived). Exhaust speed is 2*P*/(*m a*) and thrust
  is *m a*:

  | Mass | Exhaust speed | Thrust | Jet power per kilogram |
  |---|---|---|---|
  | 1,200 t | 66.7 km/s | 36.0 kN | 1.00 kW/kg |
  | 999.0 t | 80.1 km/s | 30.0 kN | 1.20 kW/kg |
  | 667.1 t | 119.9 km/s | 20.0 kN | 1.80 kW/kg |
  | 600 t | 133.3 km/s | 18.0 kN | 2.00 kW/kg |

  The page's figures are of the record's present. That the same ceiling
  bound a hull of 2712 is *assumed*: it is set by radiators, which are
  physics and not a date.
- **Heat, and what is lit** (derived; principle 8, sheet I's convention).
  Waste heat 1.2 GW. A panel at 1,200 K sheds σ*T*⁴ = 5.670 × 10⁻⁸ ×
  1,200⁴ = 117,581 W/m² from each face, and at an emissivity of 0.9 from
  both faces 211,646 W for each square metre of panel. So **5,670 m²**:
  two flat panels in one plane, each 27 m by 105 m (2,835 m²). At about
  10 kg/m² (*assumed*) they are 57 t, entered above as 60. Under way they
  glow a dull orange, because they would, and they are the one lit thing
  on the hull. With the drive down, as at the ring, nothing is lit but a
  steady point at the collar. Whether the drive is up or down inside the
  corridor is not said here.
- **Weight** (derived from the trade; *chosen*). **Nothing is spun.**
  Lasting weight is always spun (principle 13), and weight is spun where
  people live long (principle 6). A hull whose legs are five days long,
  with a ring at each end of them, carries no rotor. Under way the drive
  gives a lean aft of 3 thousandths of a g: a thing let go falls a metre
  in √(2 ÷ 0.030) = 8.2 seconds, and a person of 70 kg presses on the aft
  wall with the weight of 0.21 kg. With the drive down there is none. So
  the three were weightless for as long as the hull was neither under
  drive nor at a ring, and how long that was in 2712 is not on record
  (*What this sheet keeps shut*). It is a cost they carried knowingly, like
  the absence of a physician (`intake-2026-12-24-noor-ashby.md`, *Care*).
- **Layout** (*chosen*), nose to tail, about **185 m** (5 + 8 + 12 + 30 +
  105 + 25):
  - the nose, 5 m: the docking collar and **one lock**, which meets the
    ring's airlock of S00E01C01;
  - the crew module, 8 m: a cylinder 4 m across inside, π × 2² × 8 =
    **100 m³**;
  - *the aft compartment*, 12 m: the pressurised hold, a cylinder 6 m
    across inside, π × 3² × 12 = **339 m³**, where palleted stores ride
    on a supply run. It is aft of the crew module and joined to it by one
    hatch. This is the sheet's reading of the chapter's phrase. The
    chapter does not say what the compartment was;
  - the tank frame, 30 m: an open frame 6 m across (π × 3² × 30 = 848 m³)
    for the hull's own water and for bulk cargo in tanks. It sits between
    the people and the plant, where it also shields them;
  - the radiators, 105 m of spine;
  - the plant and the drive, 25 m.
- **Crew space** (*chosen*). One room does most things, as on any small
  hull: the watch position, the galley and the table in the crew module,
  with sleeping berths off it. **There is no bridge** (principle 11): the
  watch is a person awake and answerable, with a slate, which is how the
  model is carried in S00E01C01 (*"the data slate"*). How many berths the
  module has is not chosen, because the hull's ordinary complement is not
  on record: three were filled. **Ports:** one in the lock. Nothing
  depends on it, and the windows item stays open.
- **The modification** (canon where marked; the rest *chosen*). Four
  things, none of them to the drive:
  1. *Instruments.* Hardware of Eden's own, modified, went aboard: the
     published phrase is *"modified Eden hardware"*, and the chapters'
     *"drift-corridor telemetry"* is what it returned (both canon). The
     sheet puts it in the aft compartment (*chosen*). How many
     instruments, of what kind and on what principle is not said here or
     anywhere. A second reading of the phrase, that the hauler was itself
     Eden's hardware, is not excluded and is not chosen.
  2. *Two pressure volumes.* The aft compartment was sealed from the crew
     module for the transit (the sealing canon; the reason *chosen*): the
     instruments ride in one volume and the people in the other, and
     either holds if the other is lost. It is why the compartment was
     cross-checked twice. In 2723, on a hull the record does not name,
     the same captain still checks the aft seals herself (S00E07C02);
     nothing here makes the two hulls one.
  3. *Water where the cargo rides.* The cargo tanks of the frame carried
     water, so that the hull left at its ordinary laden mass with nothing
     aboard but itself, three people and reaction mass (*The load in
     2712*, next). Nobody could say what the far end would ask of the
     drive.
  4. *Stores for sixty days* for three (*chosen*; the chapter's own bound
     is *"hours or weeks later"*): 3 × 2.0 kg × 60 = **360 kg** of food
     at sheet I's issue figure (*assumed* to hold for another line a
     century earlier), with the air and the drinking water made from the
     tanks (oxygen 3 × 0.84 kg × 60 = 151 kg, water 3 × 4 kg × 60 =
     720 kg, against 600 t aboard).

  The hours are in the modification record, which no chapter opens. No
  figure for them is chosen.
- **The load in 2712** (derived; the load *chosen*). The light hull and
  600 t of water, **1,200 t** at undock.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | Time under drive the water buys, at 0.030 m/s² | (1/600,000 − 1/1,200,000) × 2 × 1.2 × 10⁹ ÷ 0.030² | 2,222,222 s: **25.7 days** | derived |
  | Speed change | 0.030 × 2,222,222 | **66.7 km/s** | derived |
  | The same with the hull's own tanks alone (268.2 t) | (1/600,000 − 1/868,166) × 2.667 × 10¹² | 15.9 days, 41.2 km/s | derived |
  | Fusion fuel for the whole of it | 2.4 × 10⁹ × 2,222,222 ÷ 3.4 × 10¹⁴ | 15.7 kg | derived |

  The margin was in water: about five times a supply leg's time under
  drive.
- **The approach: a seam, with its sum** (canon on both sides; nothing
  chosen). Eden's page puts the route *"within 0.003 AU of the habitat"*:
  448,794 km, 1.50 seconds by light. S00E07C02 reads as though the
  corridor takes a hull the same night it undocks: undock is at twenty to
  four, Pitch says she will stay *"until it closes"*, a copy of the logged
  margin reaches her desk *"before she had walked back to it"*, and she
  sets it aside *"to check in the morning"*. S00E01C01 reads the same way
  for 2712, less firmly.

  | Quantity | Working | Value |
  |---|---|---|
  | 0.003 AU from rest to rest at 0.030 m/s² | 2 × √(4.488 × 10⁸ ÷ 0.030) | 244,620 s: 2.83 days, peak 3.67 km/s |
  | The same without slowing | √(2 × 4.488 × 10⁸ ÷ 0.030) | 172,973 s: 2.00 days, arriving at 5.19 km/s |
  | Distance from rest in one hour | ½ × 0.030 × 3,600² | 194 km |
  | In two, three and four hours | the same, with 7,200 s, 10,800 s and 14,400 s | 778 km, 1,750 km and 3,110 km |
  | Acceleration to cover 0.003 AU in three hours | 2 × 4.488 × 10⁸ ÷ 10,800² | 7.70 m/s², 0.78 g |
  | Water spent on 0.003 AU, rest to rest, from 1,200 t | 1,200 − 1 ÷ (1/1,200,000 + 0.030² × 244,620 ÷ 2.4 × 10⁹) ÷ 1,000 | 119 t |

  So the two published readings agree only if the threshold lay some
  hundreds of kilometres from the ring, far inside the page's bound, or if
  *within 0.003 AU* is read as that bound and nothing more. The record
  gives no distance from the ring to the threshold. This sheet gives none
  and the lore page gives none. One thing does hold either way: at 1.5
  seconds by light or less, a board at the ring can show a hull's margin
  *"as it was logged"* (S00E07C02).
- **The far end** (canon distance; the sums derived). 1.4 light-years is
  1.3245 × 10¹³ km, 88,540 AU, and 511 days by light. At 300 km/s, which
  is the page's *"a few hundred at most on long hauls"* for a continuous
  drive, it is 1.3245 ×
  10¹³ ÷ 300 = 4.415 × 10¹⁰ s, **1,399 years**; at the 250 km/s a year's
  burn gives, 1,679 years. This hull, spending half its 66.7 km/s to get
  under way and half to stop, would take 1.3245 × 10¹³ ÷ 33.3 = 3.97 ×
  10¹¹ s, about 12,600 years. An ark's pulsed drive is another matter
  and is not a hauler's: at a twentieth of light, with ten years to speed
  up and ten to slow (0.25 light-years each), the rest is 0.9 ÷ 0.05 = 18
  years, about 38 years in all. *So:* for a working hull on a continuous
  drive the route is the only road home from the transit point, and no
  word of the hull could reach Eden before the hull did (S00E01C01:
  *"nothing carried faster than the ship carrying it"*). The lore page
  uses the first of these figures as *on the order of a thousand years*,
  said of a continuous drive, and no other.
- **How the hull lay at Eden** (open; not chosen). `eden-ring-rail.md`
  puts docking and cargo transfer at the habitat's *"low-gravity hub"*.
  The chapters say *"the docking ring"*, and the filed portrait shows the
  ring's passage curving up with the spin. Eden has no sheet, and a 185 m
  hull at a turning ring is a design question this sheet does not answer.
- **Surface** (principle 5; the *well kept* rule). Dull matte composite in
  greys, the honest seams of its panels, repairs made in kind, unmarked.
  **No painted name.** A hull whose captain oversaw every hour of its
  modification is kept.
- **For a picture, if one is made** (Opus's). What a frame may use: a
  plain spine about 185 m long; a small crew module and a wider hold
  behind the collar; a frame of tanks; two long flat radiator panels in
  one plane, dark at the ring and dull orange only under drive; no rotor,
  no ring, no drum; nothing lit but a point at the collar. What it may
  not show: any glow, shimmer or opening for the route, which the record
  does not describe.
- **What this sheet keeps shut.** How a route is entered, and anything of
  the corridor's inside. The distance from the ring to the threshold. How
  long the hull was gone (*"hours or weeks later"* is the captain's bound
  before she knew). What the hull's instruments recorded at the transit
  point, and how the distance was fixed. Anything at or past the terminus.
  What Renner and Dez were aboard for beyond the one thing each did that
  morning. Who built the hull, who owned it, what it was called on a
  registry, and who named it. Where it went after 2712.
- **Figures, for Opus.** Constants used: *g* = 9.80665 m/s²; 1 AU =
  1.495979 × 10¹¹ m; *c* = 299,792,458 m/s; 1 light-year = 9.4607 ×
  10¹⁵ m; σ = 5.670 × 10⁻⁸ W/m²K⁴; a year of 365.25 days.
  1. 0.030 m/s² is 3.06 thousandths of a g.
  2. The run: 447,214 s, 5.18 days, 124 hours; 6.71 km/s at turnover.
  3. *a*²*T*/2*P* = 1.677 × 10⁻⁷ per kg at 1.2 GW.
  4. The masses: 667.1 t and 67.1 t; 999.0 t and 201.0 t; 331.8 t of
     cargo; 268.2 t of water; the check to 1,200 t; the light hull's
     parts summing to 600 t.
  5. Fuel: 3.2 kg a leg; 15.7 kg for 25.7 days.
  6. The product: 0.20 kW/kg here; 2.00 days and 20.5 thousandths of a g
     at sheet I's 3.5 kW/kg.
  7. Exhaust speeds and thrusts, the four rows.
  8. Radiators: 117,581 W/m² a face; 211,646 W per square metre of panel;
     5,670 m²; 2 × 27 × 105; 57 t at 10 kg/m². The same working returns
     principle 14's own example: 20,000 m² sheds 4.2 GW.
  9. The lean: 8.2 s to fall a metre; 0.21 kg.
  10. Volumes and length: 100 m³, 339 m³, 848 m³, 185 m.
  11. Stores: 360 kg, 151 kg, 720 kg.
  12. The load in 2712: 25.7 days and 66.7 km/s; 15.9 days and 41.2 km/s.
  13. The approach: 448,794 km and 1.50 light-seconds; 2.83 days and
      3.67 km/s; 2.00 days and 5.19 km/s; 194, 778, 1,750 and 3,110 km;
      7.70 m/s² and 0.78 g; 119 t.
  14. The far end: 1.3245 × 10¹³ km; 88,540 AU; 511 days; 1,399 and 1,679
      years; about 12,600 years; about 38 years for an ark's drive.

### M. A Callisto survey craft (the *Made Fast*, Jupiter's Trojans, 2829 to 2830 UCSD)

**RULED 27 December 2026**, verbatim *"All as recommended"*: the name, the
106-day leg and the second board working the arm are all (a)
(`origin: accepted`). The other designed points stay *chosen, not ruled*.
Where a line below says a choice is not ruled, it is as first written.

As first written: **HELD, not ruled.** Added 27 December 2026 for Season 25
(`young-star-rangers-second-season-treatment.md`, *Owed before Episode 1*,
design 1), on Dermot's word of that day, verbatim *"Start the designs"*.
The design is Fable's (Fable 5.2). Every designed point is
`origin: extension` and is *chosen, not ruled*: his to amend. The name
and the length of the leg are choices 1 and 2 of
`design-2026-12-27-season-25-seven-designs.md`, and whether the second
board works the arm is its choice 8. None of the three is ruled. Each
figure is marked *canon*, *derived*, *assumed* or *chosen*. **Opus
recomputed the sums the same day and they agree**, but for the plant and
the tapered burn, which were not worked. They are numbered at the foot. Nothing here
is canon until a chapter carries it, and no picture is made from it.

- **What the record gives** (canon). Callisto Station's *"survey craft
  carry them out to the two swarms on voyages measured in months"*, and
  the station's work is *"instrument benches, buoy cradles and the long
  quiet of craft that will not be back until next season"*
  (`callisto-station.md`). One such craft *"carries seven"*. *"The crew
  deck turns, and has weight. The spine does not turn. The buoys ride on
  it in cradles, and the outside work is done there."* *"The craft's arm
  does the carrying."* A leg takes *"between three and four months"* and
  a voyage is *"about a year"*. A buoy is four tonnes. The spine has
  rails, guides, handrails and anchors, and the craft has a lock, a
  galley and a watch bill (`brigh-tennant.md`). The record gives no
  name, class, size, mass, drive or builder.
- **The name** (*choice 1, not ruled*). The *Made Fast*, in the form of
  the record's other hulls (*Sea Room*, *Steerage Way*, *Patience
  First*), from her page's *"one is made fast before the other is let
  go"*. It is painted nowhere. It is taken as the hull of her voyages of
  2823 and 2826 (*chosen*), since her page has the guide's bright line
  in the present tense. Callisto has at least one other such craft,
  which is given no name.
- **Purpose, and the crew** (derived; principle 11). It carries twelve
  buoys out, sets them, brings twelve in and comes home. Seven aboard:
  a commander, a pilot, the second board, two riggers, an instrument
  officer and a medic. Each answers for something that a person has to
  answer for: the voyage, a burn, a release, an instrument, the care of
  six others at 43 minutes' delay. Whether the craft carries a made
  mind is left unsaid, by the treatment, and this sheet says nothing
  of one.
- **The leg** (*choice 2, not ruled*; the 106 days are the treatment's).
  Sheet I's law: steady acceleration from rest to rest, turnover at the
  midpoint, *a* = 4*d*/*T*², and α₀(*R* − 1) = 8*d*²/*T*³.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | The leg | 5.2 AU, Callisto to either swarm | 7.779 × 10¹¹ m | canon |
  | Time | the treatment's | 106 days, 9,158,400 s | chosen |
  | Acceleration | 4 × 7.779 × 10¹¹ ÷ 9,158,400² | 0.03710 m/s², 3.78 thousandths of a g | derived |
  | Peak speed, at turnover | 0.03710 × 9,158,400 ÷ 2 | 169.9 km/s | derived |
  | Mean speed | 7.779 × 10¹¹ ÷ 9,158,400 | 84.9 km/s | derived |
  | The product | 8 × (7.779 × 10¹¹)² ÷ 9,158,400³ | **6.30 kW/kg** | derived |

  **This is not sheet I's product.** Sheet I takes 3.5 kW/kg from the
  page's Mars and Jupiter times, and at 3.5 this leg takes 129 days,
  which is over four months and outside her published page. At 6.30 the
  same law gives Earth to Jupiter, 4.2 to 6.2 AU, in 92 to 119 days,
  which is the page's *"three to four"* months across the whole range.
  Sheet I fits the page over 4.2 to 5.2 AU. The two readings differ, and
  the difference is flagged for Opus. Whatever the mass ratio, a hull
  that makes this leg arrives at more than 6.30 kW/kg. At 122 days, the
  top of her page's range, the product is 4.13.
- **One burn, with a turnover** (derived). Leaving on 1 November 2829,
  the craft turns over on day 53, 24 December, with the drive down for
  about an hour, and is on station on day 106, 15 February 2830. A
  *burn*, aboard, is any lighting of the main drive: two on a leg, and
  one for each move on station. An *approach* is a closing on the small
  jets. The pilot reads a written criterion aloud before each, and the
  second board answers it (the design file, section 1).
- **Water is taken on in the swarm** (derived). Over two legs with
  nothing taken on, 1/*m*(end) − 1/*m*(start) = 2 × 8*d*²/(*T*³*P*), so
  the hull as it comes home would have to carry more than 2 × 6.30 =
  12.6 kW/kg, past the page's *"edge of the possible"*. At 122 days the
  bound is 8.3, inside the edge, and a hull could just carry both loads
  at a mass ratio near 8; the store would then be chosen, not forced.
  So each swarm has a **water store**, kept
  filled from Callisto's ice by slow uncrewed tankers (the manner
  *chosen*; the page gives Callisto *"ice to make reaction mass and air
  from"*). A tanker that takes a year over the leg needs a product of
  154 W/kg, and at 1 kW/kg delivers about 87% of what it left with. The
  store is not described, and the season closes before the craft goes
  to it.
- **Mass and power** (the hull and the power *chosen*; the rest
  derived). Jet power **4.5 GW**.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | The hull, with twelve buoys | radiators 213 t; plant and drive 140; rotor 55; spine, tank, cradles, arm, lock and bench bays 44; buoys 48 | **500 t** | chosen |
  | Water for the work on station | | 60 t | chosen |
  | Arriving at the swarm | 500 + 60 | 560 t | derived |
  | 8*d*²/(*T*³*P*) | 6,302 ÷ 4.5 × 10⁹ | 1.4005 × 10⁻⁶ per kg | derived |
  | Leaving Callisto | 1 ÷ (1/560,000 − 1.4005 × 10⁻⁶) | **2,596 t**, so 2,036 t of water | derived |
  | Mass ratio, out | 2,596 ÷ 560 | 4.64 | derived |
  | After twelve moves on station | below | 505 t | derived |
  | Leaving the swarm | 1 ÷ (1/505,173 − 1.4005 × 10⁻⁶) | 1,727 t, so 1,222 t of water | derived |
  | Mass ratio, home | 1,727 ÷ 505 | 3.42 | derived |
  | Fusion fuel, each leg | 9 × 10⁹ W × 9,158,400 s ÷ 3.4 × 10¹⁴ J/kg | 242 kg | derived |

  | | Mass | Exhaust speed | Thrust | Jet power per kilogram |
  |---|---|---|---|---|
  | Leaving Callisto | 2,596 t | 93 km/s | 96 kN | 1.73 kW/kg |
  | Arriving at the swarm | 560 t | 433 km/s | 21 kN | 8.04 kW/kg |
  | Leaving the swarm | 1,727 t | 140 km/s | 64 kN | 2.61 kW/kg |
  | Arriving at Callisto | 505 t | 480 km/s | 19 kN | 8.91 kW/kg |

  As it leaves Callisto this is the page's own example: *"A hull of a
  few thousand tonnes carries a few gigawatts and some twenty thousand
  square metres of radiator."* As it arrives it is the hottest hull on
  these sheets, at 8 to 9 kW/kg against sheet I's 4.5. **The weakest
  figure here** is the plant: 140 t that gives 4.5 GW of jet power and
  as much heat. The page caps the whole ship and this hull is inside the
  cap, but the plant was not worked. For Opus.
- **On station** (*chosen*; the sums derived). Twelve sites, 500,000 km
  apart. At each a serviced buoy is set, and the old one is brought in
  to the cradle that has just been emptied. A move is four days at
  3 GW: *a* = 4 × 5 × 10⁸ ÷ 345,600² = 0.01674 m/s², 1.71 thousandths
  of a g, peaking at 2.9 km/s. Each move spends *a*²*T*/2*P* =
  1.615 × 10⁻⁸ per kg. Twelve moves (eleven between sites, and one to
  the store) take the craft from 560 t to 505.2 t, which is 54.8 t of
  the 60. Exhaust speed is 640 to 709 km/s, against sheet I's 690.
  Twelve moves are 48 days of the 150, which leaves eight and a half
  days at each site. Two jobs a site at about two outings a job is
  forty-eight outings, one in 3.1 days.
- **Heat, and what is lit** (derived; principle 8, sheet L's
  convention). Waste heat 4.5 GW. At 1,200 K and an emissivity of 0.9 a
  panel sheds 211,646 W for each square metre, from both faces, so
  **21,262 m²**: two flat panels in one plane, each 50 m by 213 m. At
  10 kg/m² (*assumed*) they are 213 t, which is more than two-fifths of
  the hull. Under way they glow a dull orange, because they would. On
  station the plant is nearly idle and they are dark. Nothing else is
  lit but the riggers' own lamps on the shaded row.
- **Weight** (principle 13; sheet I's figures, taken whole). A rotor of
  two arms turning about the spine, which is the line of thrust
  (principle 7). One arm carries **the house**, one deck, 8 m by 30 m,
  with its floor **60 m from the axis**. The other carries the stores,
  the loop water and the air plant as its counterweight, trimmed by
  pumping water. **Three turns a minute for 0.60 g** (60 × 3² ÷ 895 =
  0.603). One turn takes 20 seconds, and the floor moves at 18.8 m/s.
  The house holds seven berths, the galley, the washroom, the medic's
  bay and the two boards. Under way the thrust adds a lean aft of 3.8
  thousandths of a g. The rotor is not stopped on station.
- **The spine** (*chosen*), which does not turn. From forward: the hub,
  where the arms meet it; the lock and the lock bay, with the suits and
  the riggers' own bench; the bench bay, pressurised and without weight,
  with a port through which the arm passes in an instrument core;
  **twelve cradles in two rows of six**, with guides, rails and anchor
  points, and the arm on a track between the rows; the water tank, 10 m
  across and 26 m long; the radiators, either side of the plant; the
  drive. About 300 m in all. Dull, unmarked, and patched where it has
  been repaired. No window band and no glazed nose.
- **At Callisto** (*chosen*; `origin: accepted` 28 December 2026 with S25E01C01, *Tab First*; working in `scene-draft-2026-12-28-tab-first.md`, part A). The craft cannot come down: 2,596 t would weigh 3,208 kN on the ice against 96 kN of thrust. It lies made fast by the spine, at the tank, to the station's **mooring**, an unturning and uncrewed frame in a round orbit 100 km up (1.691 km/s; one turn in 155 minutes; over the station every 156). The rotor is not stopped there. The crew come up in the station's **tender**, which seats on the lock aft of the rotor's plane, and go through the hub and down **the way** in the house arm by car: 60 m in a minute, an eighth of Earth's weight at 12.5 m, three-fifths at the foot, and a sideways push of 0.064 of Earth's weight while the car moves. Undocking is the mooring letting go; the craft stands off on the jets before the first card is read. Under the first burn the house leans aft six millimetres in a metre.
- **On the leg** (*chosen*; `origin: accepted` 28 December 2026 with S25E02C01, *Read Aloud*; working in `scene-draft-2026-12-28-read-aloud.md`, part A). The craft turns over with its rotor turning: the hull is forced round on the jets in forty minutes (5.09 × 10⁷ N·m·s of angular momentum; about 0.2 t of water, against 0.6 t to stop and start the rotor), and the house rocks fore and aft by about a centimetre in the metre, once each turn. At the turnover the craft is 921 t and the tank a fifth full. The jets then push at 500 N along the spine to bring the water aft, and it swings across the tank with a period of 453 s before it lies still. The second line of the card creeps on a leg from two millimetres to nine, because a fixed 5.19 tonne-metres to one side of the spine is carried by a lighter craft. An hour's delay at the turnover costs 337 kg of the station's water in harder braking and 600 kg in the jets, and puts the craft on station an hour early.
- **At a cradle** (*chosen*; `origin: accepted` 28 December 2026 with S25E03C01, *Six Hours*; working in `scene-draft-2026-12-28-six-hours.md`, part A). A buoy stands in its cradle foot to the spine, on two rings of shoes in four guides three metres long: a close ring at the waist, where four latches hold it, and a loose one at the foot. The check line runs from the foot through its brake beside the cradle, and the brake is closed at the seventh mark, with the foot half a metre clear. The draw line runs from a fitting on the buoy's head to the head of the arm, a metre off, and the arm draws the buoy by it at two centimetres a second, coming up to that speed over ten seconds and off it over ten. The plan gives the draw line eighty newtons, where the arm stops of itself: a line that stretches two centimetres under eighty newtons holds 0.8 J, which is the buoy's own energy at two centimetres a second. A buoy is kept warm on a leg through its connector and its cradle is not, so a waist ring some thirty kelvin warmer than its guides is about a millimetre tight, and comes out a few centimetres to a draw until the waist is clear at a metre and a half. A buoy clear of its guides swings on its two lines with periods of 87 and 34 seconds, and the arm is moved against the swing on a rigger's count before it runs in along the draw line and closes its grip. A buoy left part-way is held by the closed brake and by the locked arm at twenty newtons. The second board shows the two line counts and the pull at the head of the arm.
- **The bill and the house's hours** (*chosen*; `origin: accepted` 28 December 2026 with S25E04C01, *The Watch Bill*; working in `scene-draft-2026-12-28-the-watch-bill.md`, part A). The commander's watch bill for the day goes up beside the galley door each morning, over the one before, and the old ones are left there. On a plain day the meal is at about fourteen hundred, as the day watch comes off and before the late watch goes up the way; on an outing day it is kept under covers for the four at the boards and outside. The pilot says aloud the hour at which the riggers are in. A closed outing plan stays in the craft's record, with its cradle, its anchor and every move, and is read with the commander's leave; an entry in the fault log carries the number of its outing. The fault log holds *check line counter, one short* three times, each cleared on the riggers' bench in the lock bay after twenty marks were drawn and counted true.
- **The check line's housing, and the riggers' kit** (*chosen*; `origin: accepted` 28 December 2026 with S25E05C01, *A Full Watch*; working in `scene-draft-2026-12-28-a-full-watch.md`, part A). The check line has a woven mark every half metre and runs at its anchor through a housing, which holds the brake and the reader that counts the marks. A sprung shoe holds the reader to the line; under the face are a strip and a small store. The count shows on the face and on the second board. Housings are kept on the rack in the lock bay, whose lamps burn through every watch, and come off it on the morning of an outing; the rest of the kit is laid in the lock the afternoon before. The lock's lamps go out with its inner door, and the lock stands at the hull's own temperature, nineteen degrees. A line is tried at its anchor before it takes a load, and a housing that has been open since it last went out is tried in the lock as well. A suit counts its hours from the closing of its seals, and a suit that has been closed is serviced before it is closed again. The craft's record has a sheet for each voyage, with a line for every outing and the state it was closed in. The twelve setting sheets for the buoys due in are on a clip at the riggers' bench, which has springs along its front edge. The fault log holds, after the three earlier entries, an entry of 9 April 2830 by R. Reyne ending in a struck *Found*, one of 10 April by B. Tennant, *one short*, not cleared, and one of 11 April by R. Reyne ending *Cause not opened*.
- **The bill from 11 May 2830, the cores and the mail** (*chosen*; `origin: accepted` 28 December 2026 with S25E06C01, *In His Own Hand*; working in `scene-draft-2026-12-28-in-his-own-hand.md`, part A). The arm is worked from the second board at all times, on the rigger's word in an outing and on the bench's word for a core. A core wants the arm six times before it is seated for good. Until 10 May the bench had the late watch and the boards the day watch on a plain day, and a core was moved in an hour kept on from 1400, on plain days at rest: twenty-two moves by 10 May, with seven old buoys in, three cores done and the fourth on the bench. From 11 May the bench has the day watch on every day, 0600 to 1400; the commander has the late watch; Sol has the night on an outing day and on the night before one, and Sol and the riggers turn about on the others. A rigger's night never ends on the morning of an outing. On a plain day the meal is still at about fourteen hundred, and the bread is made when the table has cleared; on an outing day it is made as the riggers go out. The craft's mail comes by signal from Callisto Station, forty-three minutes away, and the first board sets each leaf down from the head. A leaf that reached Callisto as cargo is sent out as a conversion, which keeps the hand, and the leaf is held at the station. The burn for the eighth site is at noon on 13 May, and six burns are then left on station.
- **The sitting of 8 June 2830** (*chosen*; `origin: accepted` 28 December 2026 with S25E07C01, *At the Criterion*; working in `scene-draft-2026-12-28-at-the-criterion.md`, part A). The burn for the tenth site is at noon on 8 June, with the thrust line at ten millimetres; the turnover is at noon on the tenth, and the card is read before its relight. A school's sealed sleeve is opened by the officer it is addressed to, in the candidate's sight, and holds a second sealed sleeve with the profile, a criterion leaf, an officer's leaf and a return sleeve. The profile runs two hours. The officer reads the criterion aloud, passes the profile under the second board's reader, which shows its seal whole, and puts the key over; the first board does not repeat a board in hold. The commander keeps the house away from the boards for the two hours, since the board's record takes every word said in the room. When hold is released the board sets its record down on leaves, face in, sealed as they come. The record and the signed officer's leaf go into the return sleeve, which is sealed when it is handed to a courier. From 8 June the return sleeve lies in the drawer under the first board, and the pilot's log lies there again.
- **The day after the sitting, 9 June 2830** (*chosen*; `origin: accepted` 28 December 2026 with S25E07C02, *No Entry for That Day*; working in `scene-draft-2026-12-28-no-entry-for-that-day.md`, part A). The bill for 9 June, with the craft under way: Thol has the day watch at the bench, Mekk and Reyne the boards, Tomasi the late watch and Vesh the night; neither board is wanted between the burn of the eighth and the card at the turnover. The pilot's log lives in the drawer again and is taken out at six. At 0604 one more leaf goes into the school's return sleeve, in front of the sealed record: Reyne's request to change track to engineering, dated that day. The flap is left open and the sleeve lies under the log. His spoken request of the eighth went to Callisto by signal at eighteen hundred that day, with the two hours of hold under it over the pilot's name. Since 11 May Tennant has read her plans on plain afternoons at the riggers' bench in the lock bay. The housing of the check line counter has lain at the back of that bench since April. The last outing before the ninth was the two hundred and ninety-second, on 5 June.
- **A lit row and a shaded row** (*chosen*). On station the craft is
  held with its radiators edge-on to the Sun, so one row of cradles is
  in sunlight and the other in the hull's shadow all day. Sunlight is a
  twenty-seventh of Earth's (canon), 50 W/m². A rail in the shaded row
  *"takes the warmth out of a glove"* (canon). The design file's
  section 6 depends on the two rows.
- **The arm** (canon that it does the carrying; the rest *chosen*). One
  arm. In an outing it is worked from the second board, on the rigger's
  word (*choice 8, not ruled*). In the hours without an outing the
  bench has it, to take cores out of the buoys in their cradles. One
  arm cannot do both at once, and the change to the watch bill in
  Episode 6 comes from that.
- **The two boards** (*chosen*). Side by side in the house, and alike.
  Either can hold the craft. *Second board* is the record's term
  (S05E03C01). The second board can be put **in hold**: cut off from
  the craft and fed a written profile, for a crew's own drills, and for
  a sitting sent out by the school. What it shows and records in hold
  is in the design file, section 1.
- **What a picture would show.** Two long flat panels, a thin spine
  with two rows of drums on it, and far forward a two-armed rotor with
  a small box on one arm. Lit hard from one side, and black on the
  other.
- **What this sheet keeps shut.** Whether the craft has a mind. Its
  builder and its age. How many such craft Callisto has beyond two. The
  water store's size, place and keeping. The other craft's name. What
  the buoys measure, and whether they have found anything.
- **For Opus: figures to check.** Each is worked in
  `design-2026-12-27-season-25-seven-designs.md`, *Figures*.
  1. The leg: 0.03710 m/s², 169.9 km/s, 84.9 km/s; day 53 is 24
     December 2829.
  2. The product: 6.30 kW/kg at 106 days; 4.13 at 122; 129 days at 3.5;
     92 to 119 days for 4.2 to 6.2 AU at 6.30.
  3. Two legs on one load: 12.6 kW/kg at 106 days, 8.3 at 122.
  4. The masses: 560 t, 2,596 t, 2,036 t; 505 t, 1,727 t, 1,222 t; the
     hull's parts summing to 500 t.
  5. Exhaust speeds, thrusts and kilowatts a kilogram, the four rows.
  6. Fuel: 242 kg a leg.
  7. The moves: 0.01674 m/s², 2.9 km/s, 1.615 × 10⁻⁸ per kg, 54.8 t,
     640 to 709 km/s, 48 days and 102.
  8. Radiators: 211,646 W/m²; 21,262 m²; 2 × 50 × 213; 213 t.
  9. The rotor: 0.60 g at 60 m and three turns a minute; 20 s; 18.8 m/s.
  10. The tanker: 154 W/kg and a ratio of 1.15.
  11. Sunlight: 1,361 ÷ 27.04 = 50.3 W/m².
  12. Not worked: the plant; a tapered burn, which would need
      6*d*²/*T*³ = 4.73 kW/kg; the Sun's pull and the two ends' own
      speeds, each a few per cent.

### N. A Line Captain's ship (the *Sufficient Cause*, lost off Dock Seven, 2831 UCSD)

Added 27 December 2026 under Dermot's standing direction of 15 December
2026, verbatim *"add new characters, locations, lore, chapters, seasons and
episodes when Fable has spare capacity"*, for the lore page
`src/lore/sufficient-cause.md` of the same day
(`intake-2026-12-27-sufficient-cause.md`). The design is Fable's (Fable 5.2).
Every designed point is `origin: extension` and is *chosen, not ruled*: his
to amend. Each figure is marked *canon*, *derived*, *assumed* or *chosen*.
**Opus has not yet checked the sums.** They are numbered at the foot, each
with its working. Nothing here is canon until a page carries it, and the
lore page carries none of this sheet's chosen or derived figures. No
picture is made from it, and no prompt is written. The hull is described
by its work.

- **What the record gives** (canon). It is a Star Rangers vessel and the
  hull of Line Captain Shepherd: *"fleet-priority meant a hull, and the
  hull it meant was hers"* (S05E06C03). It has a **flight deck** with a
  seat, at least two **boards** (*"the second board"*) and forms that can
  be put up and taken down; an **Archwarden** who *"had the hull"*; a
  **dose plate** of its own, *"behind its shielding"*; and it can stand
  off at a fold approach's outer marker for days (S05E03C01). It keeps a
  **record** of its own, *"in order and cross-referenced"* (S05E06C02,
  where the ship is not named), which held *"every certified instrument
  reading the* Sufficient Cause *had ever taken"* (S05E06C03). It swept
  *"a marker class rather than a coordinate"* on the Threshold approaches,
  held station, and was taken *"in to close the aperture"*. By its
  captain's arithmetic it *"could hold the aperture's edge stable long
  enough for the hulls to clear"*. It
  carried **shuttles**: *"eleven people in four lifts"*, *"full loads"*,
  with a **science department** that took the instrument logs out, and
  the Archwarden *"on the last shuttle"* (S05E06C03). A shuttle's hail
  left a pause *"where a shuttle waits for the ship to answer"*, and asked
  for *"a name to put against the seat"* (S15E04C01, of a hail heard in a later
  year, whose caller the record does not identify). Its log has a line at 0531, quoted under *Complement*
  (S15E08C01). The crew's word for the hull's mind was *Ship* (the same
  chapter). It was *"not recovered"* (S05E06C03 `canon_facts`; S06E00C01).
  The record gives no class, yard, year, size, mass, drive or registry,
  and no picture: `images.md` says, of the Dock Seven frame, *"The*
  Sufficient Cause *has no sheet"*. This is the sheet.
- **A second source for the bridge, kept apart** (canon, with its limit).
  S06E03C01 calls the room *"the bridge"*, gives it *"the plot"*, puts
  *"the lock"* below it, and has *"four shuttles and three couriers"* on
  one side of a sum. That chapter is inside the stalled interior, where
  the day *"ends differently each time she reaches it"*. So the bridge is
  canon as a place she reaches, and nothing the interior shows of the hull
  is taken here as the hull's plan. The sheet uses *flight deck*, which is
  the word of the day itself (S05E03C01). The two words are a seam in the
  intake.
- **Purpose** (derived). A Line Captain answers for *"a full operational
  line: multiple posts, vessels, or departments answering through one
  officer"* (`star-rangers-command-hierarchy.md`), and no message outruns
  a hull (principle 4). So her ship is what carries the line's officer to
  her posts: the hull of an **inspection circuit** (S05E03C01), with the
  line's record aboard. It is principle 12 at a smaller size and with the
  opposite weighting. A High Captain's command ship carries a theatre and
  is slow. A Line Captain's ship carries one officer, a small crew and a
  set of certified instruments, and is the quick one. Its second use is
  the one that put it off Dock Seven: a fleet-priority survey *"meant a
  hull"*, and a Line Captain's own hull is the one that can be sent.
- **The transit column** (canon; nothing derived). *"A Line Captain's ship
  made the far side of a theatre like this one in a day; a Star Captain's
  flagship ... in two. The* Fel Trohen *made it in three, laden"*
  (S05E00C02). It is a figure for a Line Captain's ship in general, read
  from another hull's sheet. The record gives a theatre no size and a
  corridor's mouth no place, so no speed and no distance is worked from
  it here. Principle 14 supplies one part of a reason and no more: the
  ends of any crossing are flown sub-light, and a hull with less to carry
  flies them sooner.
- **Complement** (canon as far as the chapters fix it; the rest left
  open). When the evacuation order was given there were **sixteen**
  aboard (11 + 1 + 4):
  - **eleven crew**, who were lifted (S05E06C03; the Guild's file says
    *"Eleven crew"*). Among them the chapters fix the Archwarden and a
    science department, and no other trade. Shepherd asks *"Comms"* for a
    channel, and the chapter does not say who or what answers;
  - **the Line Captain**;
  - **four minds of the ship's complement**, by the log: *"0531. Fourth
    lift away. Aboard: Line Captain. Of the complement, minds remaining:
    four. This hull's. Lucene-9000, posted. Xenon, berth. Lumbarian,
    berth. Lift offered to each by the Line Captain. Declined by each.
    Grounds on file."* (S15E08C01). The hull's mind *"had no frame to
    lift, and had said so"*. Lumbarian *"boarded as cargo boards, and no
    lift on the water could take him"*. Xenon *"held Lumbarian's file"*.
    Against Lucene-9000 the log has *"grounds not asked"*.

  The four are on the complement and not the inventory
  (`commissioned-standing.md`), and their standing is settled in
  `intake-2026-12-11-council-seated.md` (choices 7 to 10 and 12). The
  sheet follows it and adds nothing: no name for the hull's mind, no
  reason for any of the four beyond the grounds on file, and no link
  between their staying and anything after 0551. By principle 11 the
  eleven are there for what people must do. Which trades those are,
  beyond the two the chapters fix, is not chosen.
- **The hull's mind** (canon). *"A hull's mind is where the hull's
  instruments are"* (S15E08C01). It is a systems mind, with no frame
  (`src/glossary/robot.md`). It is one of the complement. It is given no
  name here or on the page: the crew said *Ship*, and the hull's name is
  the hull's.
- **Weight** (derived from principles 6, 7 and 13; the figures *chosen*).
  The crew lives aboard for a circuit, so the weight is spun (principle
  13). The hull points certified instruments, so it carries no net
  angular momentum (principle 7): **two rotors of two arms each, turning
  opposite ways** at the same rate, with a house at the end of each arm.
  Floors **60 m from the axis at 3 rpm**: 60 × 3² ÷ 895 = **0.60 g**, a
  turn in twenty seconds, a floor speed of 18.8 m/s. Three turns a minute
  lies between the two a minute most people adapt below and the four few
  adapt above (principle 6), and it is the rate sheet I takes for a crew
  that lives in it for five hundred days. The four houses are the berth
  house and the mess on the forward rotor, and the work house and the
  science house on the after one (*chosen*). Each is a cylinder 4.5 m
  across and 11 m long, 175 m³: 700 m³ in all, 58 m³ a head for twelve.
  The flight deck and the Line Captain's cabin are in the work house, so
  that a watch is sat in a seat with weight in it. Under drive, down
  leans aft by less than half a degree (*Figures*, 9).
- **Mass and power** (derived by sheet I's law; the masses *chosen*).
  The product α₀(*R* − 1) = 3.5 kW/kg is the record's own, taken as on
  sheet I from the Mars and Jupiter times of `the-fusion-ceiling.md`,
  and is split the same way: **1 kW/kg at departure** and **a mass ratio of 4.5**.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | The hull light, with its reserve | plant and drive 300 t; radiators 170; spine, tank frame and tanks 100; two rotors with four arms and four houses 120; scaffold generator 40; four shuttles 20; instruments and the record 15; collar, lock and cradles 10; stores 15; reserve water 10 | **800 t** | chosen (the scaffold generator *assumed*) |
  | Laden, at departure | 800 × 4.5 | **3,600 t**, of which 2,800 t is water | derived |
  | Jet power | 3,600 t at 1 kW/kg | **3.6 GW** | derived |
  | A leg of 1 AU, rest to rest | *T* = [8*d*² ÷ 3,500]^(1/3), with *d* = 1.495979 × 10¹¹ m | 3,712,140 s: **43.0 days** | derived |
  | Acceleration on that leg | 4*d* ÷ *T*² | 0.0434 m/s², 4.43 thousandths of a g | derived |
  | Peak speed, at turnover | *aT* ÷ 2 | 80.6 km/s | derived |
  | Mass at turnover | 1 ÷ (1/3,600,000 + *a*²*T* ÷ 4*P*) | 1,309 t (64% of the departure mass shed) | derived |
  | Exhaust speed and thrust, laden | 2*P* ÷ *ma*; *ma* | 46.1 km/s; 156 kN | derived |
  | Exhaust speed and thrust, light | the same at 800 t | 207 km/s; 34.7 kN | derived |
  | Fusion fuel for the leg | 2 × 3.6 × 10⁹ W × 3,712,140 s ÷ 3.4 × 10¹⁴ J/kg | 78.6 kg | derived |

  The same law gives 0.5 AU in 27.1 days and 1.5 AU in 56.3, which are
  the page's *"one to two months"* for Earth to Mars. Water is the
  reaction mass, as on sheets I and L. No mass is entered for Lumbarian.
  The log gives his figure and no chapter does, so the budget is the hull
  without him, and he rides a cradle on the spine (*Docking*, below). The
  scaffold generator's 40 t is the least supported figure on the sheet:
  no page gives one a mass. Two things a checker will meet:
  - *The hull light is 4.5 kW/kg*, as sheet I's is on arrival, between
    the working figure and the edge of the possible.
  - *This is principle 14's own example.* *"A hull of a few thousand
    tonnes at 1 kW/kg is a few gigawatts of jet power and ... some twenty
    thousand square metres of radiator."* Here it is 3,600 t, 3.6 GW and
    17,000 m².
- **Heat, and what is lit** (derived; principle 8, sheet I's convention).
  Waste heat is taken as equal to jet power, 3.6 GW. A panel at 1,200 K
  sheds σ*T*⁴ = 5.670 × 10⁻⁸ × 1,200⁴ = 117,573 W/m² from each face, and
  at an emissivity of 0.9 from both faces 211,632 W for each square metre
  of panel. So **17,011 m²**: two flat panels in one plane, one each side
  of the spine, each 63 m by 135 m (8,505 m²). At about 10 kg/m²
  (*assumed*) they are 170 t. Under drive they glow a dull orange,
  because they would, and they are the one lit thing on the hull. With
  the drive down nothing is lit but a steady point at the collar.
- **Shielding** (canon that the hull has it; where it lies *chosen*).
  S05E03C01 has the hull's dose plate *"behind its shielding"* at the
  outer marker of an active star. The water is the shield. The tank frame
  lies between the houses and the plant, and a storm cell on the spine,
  inside the tanks, seats everyone aboard for the hours of a star's
  event. A house on an arm cannot carry a shield of its own, since
  several tonnes on every square metre (principle 16) is more than the
  arm is built for.
- **Folds and corridors** (derived from principles 2 and 3; nothing
  new). The hull is taken to be **fold-capable**. The chapter has it
  taken in *"to close the aperture"*, and has its captain reckon that it
  could *"hold the aperture's edge"*, and the only plant the record gives a hull for forming, holding
  and collapsing an aperture is a scaffold generator
  (`lagrange-fold-points.md`; principle 2). So it carries one, aft of the
  tanks, and by the staging protocol it folds from a low-gradient site
  after its scaffold has formed. It is taken to hold the Safety Corps'
  hull certificate, as a Ranger hull would, and each route it folds takes
  the Navigation Corps' certificate (principle 3). No chapter says either
  thing, and the page says neither. It is taken to ride the corridors as
  any vessel does, by phase-lock (`ftl-mechanics.md`). **What its
  generator did at another operator's held aperture is not worked here**
  (*What this sheet keeps shut*).
- **Shuttles** (canon above; the number and the seats *chosen*). **Four
  shuttles of three seats**, each on a cradle forward. The number is the
  interior's and is not relied on for that reason: it is taken because
  eleven people in four full loads is 3 + 3 + 3 + 2, which is four craft
  of three seats making one lift each. That is twelve seats, one for
  everyone on the crew list, so that the hull can be emptied of its
  people in one wave. The last shuttle then left with one seat empty.
  The page does not carry the seats or the count. The word *shuttle* is
  the chapters', kept for a craft that goes between hulls (his *"Keep
  shuttle, merge"*, 27 November 2026, `intake-2026-11-27-s15e04.md`). It
  is never a surface craft, which would be a javelin or a landing craft.
  Who or what flies a shuttle is not said and is not chosen. No shuttle
  could lift Lumbarian, by the log.
- **The flight deck** (canon that it exists; its place *chosen*). Small,
  in the work house: the watch seat, a first and a second board, and the
  forms a watch puts up. A board is a matte, still, unlit sheet, read by
  the light of the room (`src/story-engine/what-the-record-refuses.md`).
  Sheets I, J and L say *no bridge*, and this hull differs because two
  chapters give it one. S05E00C02 gives the size of the Line Captain's
  cabin by comparison only: a High Captain's office aboard the *Fel
  Trohen* is *"the size of a Line Captain's cabin"*. The cabin is beside
  the flight deck (*chosen*).
- **Docking** (*chosen*; the chapters show the hull standing off). Nose
  to tail, about **300 m** (6 + 24 + 30 + 10 + 56 + 12 + 135 + 27):
  - the nose, 6 m: a docking collar and **one lock**, on the spine,
    which does not turn;
  - the cradles, 24 m: four shuttles, and the cargo cradles on which
    stores and whatever *"boards as cargo boards"* ride outside;
  - the two rotors, 30 m of spine, each on a bearing;
  - the instrument section, 10 m, held still;
  - the tank frame, 56 m: 8 m across, π × 4² × 56 = 2,815 m³, for
    2,800 t of water, with the storm cell inside it;
  - the scaffold generator, 12 m;
  - the radiators, 135 m of spine;
  - the plant and the drive, 27 m.

  In the chapters the hull lies off and a shuttle crosses: at the relay
  station it *"stood off with the others"* and the Line Captain *"went
  across"* (S05E03C01). Whether it ever lay at a station's dock by its
  collar is not on record.
- **At Dock Seven: no arithmetic** (canon wording only). The chapters put
  the hull *"on the Threshold approaches"*, *"in the thin water off Dock
  Seven"*, at *"forty kilometres"* and then *"inside twenty"*, with
  *"every shuttle in the water"*. The Combine's page puts the platform and
  the aperture in the space above that water, inside the flexure, *"joined
  to nothing on the ground"*, and says a flexure is a region. How a hull
  on a continuous drive holds station there is not worked on this sheet,
  and no distance, height or flight time off Dock Seven is derived. The
  two wordings are a seam in the intake. Only the clock is added up:

  | Time | What | Source |
  |---|---|---|
  | 0410 | Field Triumvirate convened | S05E06C03 |
  | 0447 | three Guild hulls diverted | the Guild's file |
  | about 0450 | the order (0531 less 41 minutes) | derived; *assumed* that the forty-one minutes end at the fourth lift |
  | 0531 | fourth lift away; five aboard | S15E08C01 |
  | 0538 | an event on Rook-7's uncertified arrays | S05E06C03 |
  | 0549 | the gallery's statements (0538 and eleven minutes) | S05E06C03 |
  | 0551 | *"The boundary took the ship"* | S05E06C03 |

  A lift left about every ten minutes (41 ÷ 4 = 10¼), and from the last
  lift to 0551 is twenty.
- **Surface** (principle 5; the *well kept* rule). Dull matte composite
  in greys, the honest seams of its panels, repairs made in kind. Whether
  the name was painted is not chosen: S15E08C01 has *"The name on the
  hull had been the hull's"*, which reads as a name carried or as a name
  painted, and the sheets' other hulls are unmarked.
- **For a picture, if one is made** (Opus's). What a frame may use: a
  plain spine about 300 m long; two rotors close together forward, each
  of two arms with a small closed house at the end, turning opposite
  ways; a wide frame of tanks; two long flat radiator panels in one
  plane, dark with the drive down; four small craft on cradles behind
  the collar; nothing lit but a point at the collar. What it may not
  show: Dock Seven, the aperture, the platform or what answered. The
  record gives an aperture no appearance, and *"Nothing names or shows
  the Last Stand"* (`images.md`, the Season 6 prompts).
- **What this sheet keeps shut.** How the hull closed, or held the edge
  of, an aperture it had not opened: the chapter has its captain reckon
  that it could, and a mechanism here would be new physics and a repeatable answer. What
  the aperture was, and what the boundary did to the hull at 0551. Where
  the hull is, and whether any of it is anywhere. Where its records
  stand now, and what the break at the end of them is. Which of the
  endings Shepherd reaches in S06E03C01 is the day's. What became of the
  four shuttles after they *"returned a signature throughout"*. Any
  cause between the four minds' staying and anything that followed.
  Lumbarian's figure. Who built the hull, when, and who had it before
  her.
- **Figures, for Opus.** Constants used: *g* = 9.80665 m/s²; 1 AU =
  1.495979 × 10¹¹ m; σ = 5.670 × 10⁻⁸ W/m²K⁴.
  1. The rotors: 60 × 9 ÷ 895 = 0.603 g (0.604 by ω²*r* ÷ *g*); a turn
     in 20 s; floor speed 2π × 60 ÷ 20 = 18.8 m/s.
  2. The houses: π × 2.25² × 11 = 174.9 m³; four are 699.8 m³; 58.3 m³
     a head for twelve.
  3. The light hull's parts sum to 800 t; 800 × 4.5 = 3,600 t; 2,800 t
     of water; 3.6 GW.
  4. The leg of 1 AU: *T*³ = 8 × (1.495979 × 10¹¹)² ÷ 3,500 = 5.1153 ×
     10¹⁹ s³; *T* = 3,712,140 s, 42.96 days; *a* = 0.04342 m/s², 4.43
     thousandths of a g; peak 80.6 km/s. The law checks: 1/800,000 −
     1/3,600,000 = 9.722 × 10⁻⁷ per kg, and *a*²*T* ÷ 2*P* is the same.
  5. The other legs: 0.5 AU in 27.07 days at 5.58 thousandths of a g;
     1.5 AU in 56.30 days at 3.87; 5.2 AU in 128.96 days at 2.56.
  6. Turnover mass 1,309 t; 63.6% shed.
  7. Exhaust speeds 46.06 and 207.3 km/s; thrusts 156.3 and 34.74 kN;
     1.0 and 4.5 kW/kg.
  8. Fuel: 78.6 kg for the leg.
  9. The lean: a person of 70 kg presses aft with the weight of 0.31 kg;
     down tilts aft by arctan(0.0434 ÷ 5.92) = 0.42°.
  10. Radiators: 117,573 W/m² a face; 211,632 W per square metre of
      panel; 17,011 m²; 2 × 63 × 135 = 17,010 m², which sheds 3.600 GW;
      170 t at 10 kg/m². Sheet L prints 117,581 and 211,646 for the same
      two steps, which is σ taken as 5.6704 × 10⁻⁸; the difference is
      seven parts in a hundred thousand.
  11. The tanks: π × 16 × 56 = 2,815 m³. The length: 300 m.
  12. Stores, inside the 15 t: 12 × 2.0 kg × 180 days = 4,320 kg of food
      at sheet I's issue figure (*assumed* to hold on a Ranger hull;
      the 180 days *chosen*).
  13. The clock: 0531 less 41 minutes is 0450; 0450 less 0410 is forty
      minutes; 0450 less 0447 is three; 0551 less 0531 is twenty; 0538
      and eleven is 0549; 41 ÷ 4 = 10.25.
  14. The count: 11 + 1 + 4 = 16 at the order; 1 + 4 = 5 at 0531;
      3 + 3 + 3 + 2 = 11; 4 × 3 = 12.

### O. A High Captain's command ship (the *Fel Trohen*, High Captain Wender's from 2831 UCSD)

Added 28 December 2026 under Dermot's standing direction of 15 December
2026, verbatim *"add new characters, locations, lore, chapters, seasons and
episodes when Fable has spare capacity"*, for the lore page
`src/lore/fel-trohen.md` of the same day
(`intake-2026-12-28-fel-trohen.md`). The design is Fable's (Fable 5.2).
Every designed point is `origin: extension` and is *chosen, not ruled*: his
to amend. Each figure is marked *canon*, *derived*, *assumed* or *chosen*.
**Opus recomputed the sums the same day and they agree.** They are numbered at the foot, each
with its working. Nothing here is canon until a page carries it, and the
lore page carries none of this sheet's chosen or derived figures. No
picture is made from it, and no prompt is written. **Principle 12's open
item stands.** The class, the size, how a session is hosted and the reason
for the slower arrival are his. This sheet coins no class, says nothing of
how a session is hosted, gives no reason for the slower arrival beyond
mass, and chooses a size only so that the sums can be done.

- **What the record gives** (canon). The order of late spring 2831 UCSD
  has *"Command ship: Fel Trohen, at yard, crewed."* (S05E00C02). The
  staff's schedule *"ran to three pages. Records. Weighing. Relay. A watch
  across the whole theatre's traffic."*, with *"Every post on it filled
  from the lists, by the Corps, in the ordinary way, except one"*, the
  chief of staff. From outside, once, from *"the yard's own tender"*:
  *"the hull was long and deep and had the lines of a thing built to carry
  weight and keep it dry. Not a ship. A building with a drive in it."*
  Inside: *"A records deck, two decks of it"*, with the theatre's files
  coming aboard *"in sealed crates"* and *"the people who weighed them
  already at the desks"*; *"A relay watch across the whole theatre's
  traffic."*; *"A room with a long table and a seal on the wall where the
  Council would sit when it sat here."*; the High Captain's office, *"the
  size of a Line Captain's cabin"*, which *"had been the previous High
  Captain's, and still looked it"*; *"A chief of staff's office beside it,
  empty."*; and the flight deck, of which the chapter says *"It was
  small."* A Principal holds the flight deck, *"a pilot on the navigation
  track with a certified boundary plate beside the rank bars"*, and gives
  the High Captain *"the hull's sheet"*, which has a transit column. On
  the first day people stand, sit and work at desks, and crates come
  aboard, while the hull lies at the yard. Six weeks on (S05E02C01) an order goes
  *"across the eight paces to the other door, which stood open, as it had
  since the first day"*; the staff office sends by *"the relay"*; a
  bulkhead of the High Captain's office keeps the outline of *"the previous
  High Captain's theatre chart"*; and of the records deck, *"They keep what
  comes down for fair copy, sent or unsent."* In the early autumn the hull
  is *"in at Threshold that week for the inspection review"* (S05E06C02).
  `star-rangers-command-hierarchy.md` has a command ship as *"less a
  starship than a headquarters that moves"*, and says *"The record does not
  gloss the name"*. The record gives no class, yard, year, size, mass,
  drive or registry, no count of the people aboard, and no picture of the
  outside: `images.md` says *"The hull is not pictured."* and *"The ship
  still has no sheet."* This is the sheet.
- **Purpose** (canon; principle 12). A High Captain answers for a theatre,
  and no message outruns a hull (principle 4). So the theatre's command,
  its records and the people who weigh them travel with her, and the ship
  is *"crewed for that work rather than for flying"* (the same page). It
  is sheet N's opposite. A Line Captain's ship carries one officer, a
  small crew and a set of certified instruments, and is the quick one. A
  command ship carries a theatre, and is the slow one. It is unarmed, like
  every Ranger hull (principle 12).
- **The transit column** (canon; two checks derived; no speed and no
  distance). *"A Line Captain's ship made the far side of a theatre like
  this one in a day; a Star Captain's flagship, which she had just stepped
  off, in two. The* Fel Trohen *made it in three, laden, and would always
  be laden, because what she carried was the theatre, and a theatre did not
  get lighter."* The record gives a theatre no size and a corridor's mouth
  no place, so no speed and no distance is worked from the column here, as
  on sheet N. Two checks bound what it can be.
  1. *It is not a sub-light figure.* On sheet I's law at the record's
     product of 3.5 kW/kg, a day from rest to rest covers √(3,500 ×
     86,400³ ÷ 8) = 531,202 km, which is 1.77 seconds by light, and even
     that asks 0.285 m/s², 29 thousandths of a g, where the page allows
     *"a few thousandths of a g"*. At the 0.0434 m/s² of sheet N's own
     leg, a day covers 0.0434 × 86,400² ÷ 4 = 80,995 km. A summary from the far side of this theatre
     was *"thirty hours on the relay"* (S05E02C01), where light would
     have crossed either distance in under two seconds. So the column is
     a figure for a crossing by channel, with sub-light ends.
  2. *Mass alone does not make three days of one.* For the same sub-light
     leg, sheet I's law gives a time that goes as the product to the power
     of minus one third. This hull's product is 0.45 kW/kg (*Mass and
     power*, below) against sheet N's 3.5, so every sub-light leg takes it
     (3,500 ÷ 450)^(1/3) = 1.98 times as long. Three times as long would
     need a product of 3,500 ÷ 27 = 130 W/kg. And the time spent in a
     corridor is no hull's to shorten: *"on the order of one light-year per
     day"* is *"close to a ceiling"* for any vessel (`ftl-mechanics.md`).

  So on these masses the hull's weight gives part of the difference and
  not all of it. The rest is not worked. The chapter has the other half
  in the yard's own note: *"We can shave it a little with the records deck
  sealed and the relay watch standing down for the transit, if a crisis
  asked."* That is canon wording. It says that a headquarters at work
  costs the hull time in transit, and it does not say how. No mechanism
  is given here. It is the open item's *reason for the slower arrival*,
  and it is his.
- **The relay's clock** (canon; only added up). The summary was *"thirty
  hours on the relay"* coming, and the order *"would be thirty hours going
  back"*: sixty hours, which is the chapter's *"sixty hours the round
  trip"*. The station is *"three days away"* as this hull flies, 72 hours,
  so the relay is 72 ÷ 30 = 2.4 times as quick as the hull. It is slower
  than a Line Captain's ship, by 30 ÷ 24 = 1.25. The reply is in the
  theatre's summary *"on the ninth day"*. Nothing is derived from these
  but the two ratios.
- **Complement** (canon for who is named; the count *chosen*, for the
  sums only). The chapters fix the High Captain; the chief of staff, a
  Chief; a Principal on the flight deck; the people who weigh the files;
  and a clerk of the records deck. They give no number. Principle 11
  sizes a crew by the people-work, and here that is weighing, keeping and
  watching. The sheet takes **54 aboard and berths for 60**:

  | Post | Count | Mark |
  |---|---|---|
  | The High Captain | 1 | canon |
  | The chief of staff | 1 | canon |
  | Weighing: the desks of the staff | 16 | chosen |
  | Records | 12 | chosen |
  | The relay watch: four seats, three watches | 12 | chosen |
  | The flight deck: the Principal and three, one seat a watch | 4 | canon that a Principal holds it; the three *chosen* |
  | Plant and hull, beside the hull's machines | 2 | chosen |
  | Medical | 2 | chosen |
  | Mess and stores | 4 | chosen |
  | **Aboard** | **54** | |

  That is 53 posts on the schedule and the High Captain. It lies inside
  the Lee-class's forty to sixty, which principle 11 calls the largest
  crew in the record, and does not pass it. The schedule's four heads are
  read as three departments: scene 3 of the chapter has *"A relay watch
  across the whole theatre's traffic"* as one thing. Six berths are in
  hand for people in passage. No berths are counted for a sitting
  Council: the number of High Captains is not on record, and how a
  session is hosted is the open item's.
- **Weight** (derived from principles 6, 7 and 13; the figures *chosen*).
  The staff lives aboard, so the weight is spun (principle 13). The
  relay watch's arrays and the hull's instruments must hold still, so the
  hull carries no net angular momentum (principle 7): **two rotors of two
  arms each, turning opposite ways** at the same rate, with a house at
  the end of each arm. **The rotors turn at the berth.** The chapter has
  people standing, sitting and at desks on a hull lying at a yard, and
  nothing but spin gives a moored hull weight. Floors **60 m from the
  axis at 3 rpm**: 60 × 3² ÷ 895 = **0.60 g**, a turn in twenty seconds,
  a floor speed of 18.8 m/s. These are the figures of sheets I and N: a
  command ship is given no heavier a floor than the hulls it commands.
  Each house is a cylinder **10 m across and 36 m long**, lying along the
  axis so that its decks run long and level: 2,827 m³ a house, 11,310 m³
  in all, 188 m³ a berth. Its own axis is 58 m from the spin axis, so it
  spans 53 m to 63 m. Each has **two decks**, at 60 m and 56.5 m from the
  spin axis, which weigh 0.60 and 0.57 g. They are 9.2 m and 9.5 m wide,
  each with 3.5 m of height at the middle, and there is up to 3 m of hold
  under the lower one: 673 m² of deck a house, 45 m² a berth. The four
  houses are (*chosen*):
  - *the records house*, forward rotor: the records deck on both decks,
    which is the chapter's *"two decks of it"*, with the flight deck at
    the forward end of the upper one, so that the High Captain *"went
    down to the records deck"* from it;
  - *the staff house*, forward rotor, on the other arm: the weighing
    desks and the relay watch on the lower deck, and above them the High
    Captain's office and the chief of staff's office, eight paces apart;
  - *the table house*, after rotor: the room with the long table, the
    mess and the medical bay;
  - *the berth house*, after rotor, on the other arm.

  Under drive, down leans aft by about a tenth of a degree (*Figures*, 9).
  Two equal rotors turning opposite ways leave the hull no net spin to
  fight, so it is swung at turnover without braking either (*chosen*, on
  principle 7), and the work in the houses does not stop.
- **The shell** (*chosen*, to meet the chapter's words). The rotors turn
  inside a fixed, unpressurised shell: a plain cylinder **132 m across and
  80 m long** (2 + 36 + 4 + 36 + 2), closed at both ends, which does not
  turn. Its wall is 3 m clear of the houses' outer sides. It gives the hull the outline the chapter reports: long and deep,
  and a building more than a ship. It has three uses. Tenders, boats and
  couriers can come alongside a headquarters at any hour without an arm
  sweeping past them. The still surface carries the relay watch's arrays.
  And the houses are shaded from the sun and from the radiators. It is
  thin: 60,545 m² at about 10 kg/m² (*assumed*) is 605 t. It is not the
  shield (*Shielding*, below). What Wender meant by *"keep it dry"* is the
  chapter's and is not explained here.
- **Mass and power** (derived by sheet I's law; the masses *chosen*). The
  plant is **sheet N's plant**, 3.6 GW of jet power, in a hull five times
  sheet N's weight when light. That is the design: a headquarters is not
  built round its drive.

  | Quantity | Working | Value | Mark |
  |---|---|---|---|
  | The hull light, with its reserve | plant and drive 300 t; radiators 170; spine, tank frame and tanks 330; two rotors with four arms and four houses, fitted, 1,940; the shell 610; the records and their cases 200; the relay arrays and the hull's instruments 60; collar, locks and cradles 60; four boats 40; stores 90; reserve water 200 | **4,000 t** | chosen (the shell and the records *assumed*) |
  | Laden, at departure | 4,000 × 2 | **8,000 t**, of which 4,000 t is water for the drive | chosen |
  | Jet power | sheet N's plant | **3.6 GW**, 0.45 kW/kg laden | chosen |
  | The product | 0.45 kW/kg × (2 − 1) | **0.45 kW/kg**, against the record's 3.5 | derived |
  | A leg of 1 AU, rest to rest | *T* = [8*d*² ÷ 450]^(1/3), with *d* = 1.495979 × 10¹¹ m | 7,354,890 s: **85.1 days** | derived |
  | Acceleration on that leg | 4*d* ÷ *T*² | 0.0111 m/s², 1.13 thousandths of a g | derived |
  | Peak speed, at turnover | *aT* ÷ 2 | 40.7 km/s | derived |
  | Mass at turnover | 1 ÷ (1/8,000,000 + *a*²*T* ÷ 4*P*) | 5,333 t (33% of the departure mass shed) | derived |
  | Exhaust speed and thrust, laden | 2*P* ÷ *ma*; *ma* | 81.4 km/s; 88.5 kN | derived |
  | Exhaust speed and thrust, light | the same at 4,000 t | 162.7 km/s; 44.2 kN | derived |
  | Fusion fuel for the leg | 2 × 3.6 × 10⁹ W × 7,354,890 s ÷ 3.4 × 10¹⁴ J/kg | 155.8 kg | derived |

  The same law gives 0.5 AU in 53.6 days and 1.5 AU in 111.5, against
  sheet N's 27.1 and 56.3. Water is the reaction mass, as on sheets I, L
  and N. The houses' 1,940 t is sheet N's ratio (120 t for 700 m³) taken
  to 11,310 m³. The records' 200 t is the least supported figure on the
  sheet: no page says what a theatre's files weigh, or what they are kept
  on. Two things a checker will meet:
  - *The hull flies far below the record's product*, 0.45 against 3.5.
    The page's Mars and Jupiter times are a working hull's, and this is
    not one. Light, it is 0.9 kW/kg, under the working figure of 1.
  - *The acceleration is at the low edge of the page's words.* A little
    over one thousandth of a g is fewer than *"a few thousandths"*. That
    is what the same plant does with more than twice the mass.
- **Heat, and what is lit** (derived; principle 8, sheet I's convention).
  Waste heat is taken as equal to jet power, 3.6 GW, so the radiators are
  sheet N's: 17,011 m², two flat panels in one plane, one each side of
  the spine, each 63 m by 135 m, 170 t at about 10 kg/m² (*assumed*). The
  headquarters' own heat is small beside the plant's: taken as 1 MW
  (*assumed*), it needs 4.7 m² of panel. Under drive the panels glow a
  dull orange, because they would, and they are the one lit thing on the
  hull. With the drive down, as at a yard, nothing is lit but a steady
  point at the collar.
- **Shielding** (*chosen*; the chapters say nothing of it). The water is
  the shield, as on sheet N. The tank frame lies between the houses and
  the plant, and a storm cell inside the tanks seats sixty for the hours
  of a star's event. A house on an arm cannot carry a shield of its own
  (principle 16, and sheet N), and the shell is too thin to be one.
- **Folds and corridors** (nothing chosen). No chapter has the hull fold,
  and whether it is fold-capable is not chosen: no scaffold generator is
  entered in the mass. It is taken to ride the corridors as any vessel
  does, by phase-lock (`ftl-mechanics.md`), and to hold the Safety Corps'
  hull certificate as a Ranger hull would (principle 3). No chapter says
  either thing, and the page says neither.
- **The relay watch, the boats and the collar** (derived from principle
  4; the counts *chosen*). Nothing carries a message but a hull
  (`ftl-mechanics.md`: *"a vessel, drone, or courier"*), so a watch
  across a theatre's traffic is a watch across what hulls bring and take.
  The sheet gives it four seats in the staff house and its arrays on the
  shell, and gives the hull **two cradles for couriers alongside**. The
  chapters name no carrier for this theatre's relay, and none is chosen.
  **Four boats** ride cradles forward, for people and sealed cases
  between hulls. The chapter has the new High Captain cross by the yard's
  tender, *"which a High Captain did not, as a rule"*, and does not say
  what a High Captain does as a rule. The nose carries the docking collar
  and **two locks**, on the spine, which does not turn. Crates come in at
  the collar, along the spine to a rotor's hub, and down an arm.
- **The flight deck** (canon that it is small and who holds it; its place
  *chosen*). At the forward end of the records house's upper deck, at
  0.57 g. A seat for
  the watch, and the instruments *"in the places she would have put
  them"*. A board is a matte, still, unlit sheet, read by the light of the
  room (`src/story-engine/what-the-record-refuses.md`). The hull's sheet
  is a sheet in that sense too, handed across and read standing. Sheets
  I, J and L say *no bridge*. This hull has a flight deck because the
  chapter gives it one, as sheet N's has.
- **The Council's room** (canon that it exists; its place *chosen*). In
  the table house: the long table, and the seal on the wall. The number
  of seats is not chosen, since the number of High Captains is not on
  record. How a session is hosted (whose ship, by what turn, and how the
  others come) is the open item's and is not chosen. No chapter shows a
  session aboard this hull.
- **Layout** (*chosen*), nose to tail, about **350 m** (8 + 32 + 80 + 12
  + 54 + 135 + 27):
  - the nose, 8 m: the docking collar and two locks;
  - the cradles, 32 m: four boats, two couriers alongside, and stores;
  - the shell, 80 m, 132 m across, with the two rotors inside it;
  - the still section, 12 m: the hull's instruments, held still;
  - the tank frame, 54 m: 10 m across, π × 5² × 54 = 4,241 m³, for
    4,000 t of water for the drive and the 200 t reserve, with the storm
    cell inside it;
  - the radiators, 135 m of spine, 126 m across the two panels;
  - the plant and the drive, 27 m.

  The shell and the radiators are nearly the same width, so from abeam
  the hull is one deep block forward and a long flat tail.
- **The hull's machines, and its mind** (nothing chosen). The council
  note of 11 December has the hull come *"with its own machines on its
  own books"* (`intake-2026-12-11-council-seated.md`, choice 8 (a),
  `origin: accepted`). That is on no page, and this sheet does not put it
  on one. No chapter gives the hull a systems mind, a name for one, or a
  made mind on its complement. None is entered in the count of 54, and
  none is named here.
- **Stores** (*chosen*). A year for sixty: 60 × 2.0 kg × 360 days =
  43,200 kg of food at sheet I's issue figure (*assumed* to hold on a
  Ranger hull), inside the 90 t.
- **Surface** (principle 5; the *well kept* rule). Dull matte composite
  in greys, the honest seams of its panels, repairs made in kind. Whether
  the name is painted is not chosen: the sheets' other hulls are
  unmarked. The two filed frames of the inside
  (`s05e00c02.jpg`, `s05e02c01-returned.jpg`) guessed sand-coloured walls
  and a blue-grey floor, and `images.md` records that as a guess.
- **For a picture, if one is made** (Opus's). What a frame may use: a
  plain closed cylinder about 130 m across and 80 m long, with nothing
  turning that can be seen; a short nose forward of it with a collar and
  small craft on cradles; a frame of tanks behind it; two long flat
  radiator panels in one plane, dark with the drive down; nothing lit
  but a point at the collar. What it may not show: a window band, a
  glazed nose, a lit flank, a painted name, or any second command ship
  lying by for a session, which is not designed.
- **What this sheet keeps shut.** What the name means, whose language it
  is in, and who gave it. The yard, by name or place. The previous High
  Captain, by name, people or date, and how the theatre came open. The
  theatre, by name, extent or posts, and so any distance or speed. What
  the yard's note would change, and by how much. How a session of the
  Council or the Triumvirate is hosted, and how many sit. The hull's
  class, builder and year. Where the hull lay at Threshold, a station on
  a shore, and where it went after that week.
- **Figures, for Opus.** Constants used: *g* = 9.80665 m/s²; 1 AU =
  1.495979 × 10¹¹ m; *c* = 299,792,458 m/s; σ = 5.670 × 10⁻⁸ W/m²K⁴.
  1. The column's first check: 86,400³ = 6.44973 × 10¹⁴; × 3,500 ÷ 8 =
     2.82175 × 10¹⁷ m²; the root is 531,202 km; ÷ *c* = 1.77 s; 4*d* ÷
     *T*² = 0.2846 m/s², 29 thousandths of a g. And 0.0434 × 86,400² ÷ 4
     = 80,995 km, 0.27 s by light.
  2. The column's second check: 3,500 ÷ 450 = 7.778; its cube root is
     1.981. 3,500 ÷ 27 = 129.6.
  3. The relay: 30 + 30 = 60; 72 ÷ 30 = 2.4; 30 ÷ 24 = 1.25.
  4. The count: 1 + 1 + 16 + 12 + 12 + 4 + 2 + 2 + 4 = 54; 54 − 1 = 53
     posts; 60 − 54 = 6 berths in hand.
  5. The rotors: 60 × 9 ÷ 895 = 0.603 g (0.604 by ω²*r* ÷ *g*); a turn
     in 20 s; floor speed 2π × 60 ÷ 20 = 18.8 m/s. The upper deck: 56.5
     × 9 ÷ 895 = 0.568 g. A house's axis at 58 m: 58 − 5 = 53 m and 58 +
     5 = 63 m; 66 − 63 = 3 m to the shell. Deck widths, by 2√(5² − *h*²)
     with *h* the deck's distance from the house's axis: 2√(25 − 2²) =
     9.17 m at 60 m, and 2√(25 − 1.5²) = 9.54 m at 56.5 m. Height above
     the upper deck at the middle: 56.5 − 53 = 3.5 m. Hold under the
     lower deck: 63 − 60 = 3 m.
  6. The houses: π × 5² × 36 = 2,827.4 m³; four are 11,309.7 m³; 188.5 m³
     a berth for sixty. Deck: 36 × (9.165 + 9.539) = 673.4 m² a house;
     2,693 m² in all; 44.9 m² a berth. 11,310 m³ × (120 ÷ 700) t/m³ = 1,939 t, entered
     as 1,940.
  7. The shell: 2π × 66 × 80 = 33,175 m²; two ends, 2π × 66² = 27,370 m²;
     60,545 m² in all; 605 t at 10 kg/m², entered as 610. 2 + 36 + 4 +
     36 + 2 = 80.
  8. The light hull's parts: 300 + 170 + 330 + 1,940 + 610 + 200 + 60 +
     60 + 40 + 90 + 200 = 4,000 t; 4,000 × 2 = 8,000 t; 3.6 GW ÷ 8,000 t
     = 0.45 kW/kg; 3.6 GW ÷ 4,000 t = 0.9 kW/kg.
  9. The leg of 1 AU: *T*³ = 8 × (1.495979 × 10¹¹)² ÷ 450 = 3.9786 ×
     10²⁰ s³; *T* = 7,354,890 s, 85.13 days; *a* = 0.011062 m/s², 1.128
     thousandths of a g; peak 40.68 km/s. The law checks: 1/4,000,000 −
     1/8,000,000 = 1.25 × 10⁻⁷ per kg, and *a*²*T* ÷ 2*P* is the same.
     The lean: a person of 70 kg presses aft with the weight of 0.079 kg;
     down tilts aft by arctan(0.01106 ÷ 5.92) = 0.107°.
  10. The other legs: 0.5 AU in 53.63 days at 1.42 thousandths of a g;
      1.5 AU in 111.55 days at 0.99; 5.2 AU in 255.5 days at 0.65.
  11. Turnover mass 5,333 t; 33.3% shed. Exhaust speeds 81.36 and
      162.7 km/s; thrusts 88.50 and 44.25 kN. Fuel: 155.8 kg for the leg.
  12. Radiators: 117,573 W/m² a face; 211,632 W per square metre of
      panel; 17,011 m²; 2 × 63 × 135 = 17,010 m². One megawatt needs
      1,000,000 ÷ 211,632 = 4.7 m².
  13. The tanks: π × 25 × 54 = 4,241 m³. The length: 8 + 32 + 80 + 12 +
      54 + 135 + 27 = 348 m. The radiators' span: 2 × 63 = 126 m.
  14. Stores: 60 × 2.0 × 360 = 43,200 kg.

---

## How a prompt uses this

1. Name the class and the page; quote the canon figures; pick the derived
   ones from the sheet or state new ones here first.
2. Say where the weight comes from and where the heat goes, in the frame:
   a drum or ring that could turn, radiators that could radiate.
3. Light almost nothing. No glazed nose, no window band, no lit flank, no
   engine glow at coast. The sun lights it from one side.
4. Keep the standing negative, and add: *glazed cockpit, window band, engine
   glow, lit flank, sleek hull, fins, wings, antenna forest, painted name*.
5. Record the picture against its sheet in `images.md`: which figures it
   used, which it guessed.

## Open items (his)

- Ark drum figures (A), and whether the Currach hulls were one drum or two.
- Whether the Lee-class counter-rotates or carries one drum (B).
- ~~The Tally's weight at the Mooring (A).~~ Ruled 15 December 2026: the drum
  turns, no figure stated (`far-edge-season-treatment.md`, choice 8 (a)).
- The Threshold-class shape (E).
- Whether any ship in the record has windows at all beyond ports.
- ~~The record's strongest hull material (principle 16).~~ Ruled 20 December 2026, verbatim: *"Allow nanotube hulls by 2826"*. Bulk nanotube-class hulls can be built by the record's present, so a habitat up to about 1,000 km in radius is possible. Who builds them, and whether any such habitat exists, is not ruled.
- Antariksha's hub figures (G): its diameter and length, whether a spine runs the full axis, and where docking sits; the page fixes the drums and the hub's purpose and nothing else.
- Ligeia's ring figures (H): its diameter and spin rate, how many spokes, how many people it holds, and whether its hub carries the Authority's docks alone or a landing-craft yard as well; the page fixes full spin gravity, high orbit around Titan and the ring, and nothing else.
- The High Captain's command ship (principle 12): its class name, its size, how a session is hosted (whose ship, by rotation or by the Triumvirate's), and whether it gets a sheet (G) before any page or picture needs it. It has a sheet since 28 December 2026: sheet O, for the *Fel Trohen*, which chooses a size for its sums and rules nothing. On 30 December 2026 he ruled that sheet O's figures stay as the *Fel Trohen*'s working size, on the sheet only (`intake-2026-12-28-fel-trohen.md`). The class name, the size of a command ship as a class, how a session is hosted and the reason for the slower arrival are still open here.
- The far-edge hauler (I). The length of the leg and the mooring's unexplained
  distance are **ruled, 15 December 2026** (H1 (a) and H2 (a), in the sheet).
  The rest is *chosen, not ruled*, and his to amend. None of it waits on an
  answer.
  - Shown to him as his to amend, and not as ruled:
    - the names (*Gudrid*, Ragnhild Haugland, Eskil Rønning, Birger
      Forsberg, Hrafn Einarsson, Wanjiru Njoroge);
    - Calla Brede's office (the Survey Corps' liaison staff);
    - five for four: the four hands the protocols are taken to require, the
      1.6 kg ration, the 2.0 kg issue and the eight-hour hand's day.
  - Not shown to him:
    - the rotor's figures (two houses 60 m out, 3 rpm, 0.60 g);
    - that a Line hull has no master apart from its senior pilot;
    - the ship's day (all but its clock and the two hours after the meal,
      below);
    - the cast-off day (day 75 of 2838).
  - Canon since S19E01C01 (15 December 2026, #2860): the names of the hull
    and its four crew, Calla Brede's post, the senior pilot as a hull's only
    master, and Knarrheim's clock. He was told of all but the clock before it
    merged (`intake-2026-12-15-s19e01.md`, *The ruling*). He was told of the
    clock later the same evening and answered *"Approved"* (`origin: accepted`;
    the same intake, *Approved later the same evening*).
  - Canon since S19E02C01 (15 December 2026, #2862), and accepted by him with
    it (*"Yes to both, as recommended"*): that a medic's word on rest binds the
    senior pilot too, and the two hours after the evening meal, as the figure
    in Calla Brede's order (`intake-2026-12-15-s19e02.md`, *The ruling*).
  - Canon since S19E03C01 (16 December 2026, #2865), and accepted by him with
    it (*"Yes as recommended"*): the crossing on day 470, and that the
    Survey's readers cross in the hauler's tender
    (`intake-2026-12-15-s19e03.md`, *The ruling*).
  - Canon since S19E04C01 (16 December 2026, #2870), and accepted by him with
    it (*"Yes, as recommended"*): one sealed canister a person a day, said to
    hold 2 kg, against a ration of 1.6 kg
    (`intake-2026-12-16-s19e04.md`, *The ruling*). Also on the page, and not
    listed to him in chat: that the manifest counts canisters and nobody
    aboard weighs one, that what a canister holds above the ration is entered
    nowhere, that the four hands' two hours are on no page, and that a machine
    keeps the log of the air and the water. The 480 days of the leg home,
    ruled already (H1 (a)), are first stated there. Not on any page yet: the
    rule of four hands, the eight-hour hand's day, and the totals of the
    margin.
  - On the page in S19E05C01 (ruled 16 December 2026, (a) on all ten
    choices, #2885): that the leg's
    stores come down from the spine by the week, that the assayer weighs each
    week's canisters on the balance of his bench, and that every canister
    weighed so far holds more than the 1.6 kg ration and none holds exactly
    2 kg. No figure in grams is given. The inbound day counts it uses (the
    fiftieth to the fifty-third days of the leg home, days 520 to 523 of the
    run) are worked from this sheet's table
    (`intake-2026-12-16-s19e05.md`). Five of the seven episodes are now on
    the page. Still on no page: the rule of four hands, the eight-hour hand's
    day, and the totals of the margin.
  - On the page in S19E06C01 (ruled 16 December 2026, (a) on all
    thirteen choices, #2887): turnover as this sheet has
    it. The drive goes down; the one rotor is braked to rest by steam jets at
    its houses in a quarter of an hour; the hull is swung on its jets in
    twenty minutes, with ten minutes of checks; the rotor is spun up in a
    quarter of an hour and the drive comes up. The company sits belted at the
    table, the watch is kept there, and nobody speaks. A leg is begun so that
    this falls at the end of an evening meal, and the convoy turns together.
    No figure of the rotor and no tonnage is given. Chosen for the chapter,
    beyond this sheet (`intake-2026-12-16-s19e06.md`, with the arithmetic):
    a steady push from the jets, so that weight goes as the square of the
    turn rate (half gone 4.4 minutes into the braking, and 56% of it back in
    the last five minutes of the spin-up); a belt and a floor catch at each
    chair; the jets heard in the floor; each hull calling its turnover; and
    the senior pilot flying it from her chair whoever has the watch. Turnover
    is day 710, the two hundred and fortieth of the leg home, day 55 of 2840.
    Six of the seven episodes were then on the page.
  - On the page in S19E07C01 and S19E07C02 (ruled 16 December 2026, (a) on
    all twenty choices, #2889; `intake-2026-12-16-s19e07.md`, with the
    arithmetic): the margin, as
    this sheet has it, counted on the leg home alone. On the page for the
    first time: the rule of four hands, the eight-hour hand's day, the
    thirty-two hours the hull sets, the twenty days in hand, and the three
    hundred and twenty canisters sealed in the spine at the leg's end (140
    and 180). Three things come out differently from this sheet's table,
    each because a published chapter binds the count, and each was a choice
    put to him:
    - *Stores.* The sheet's 1,344 kg is the figure at the nominal weight for
      all 3,360 canisters of the leg. S19E04C01 opened the books on the
      fourth day, so the 28 canisters of the first four mornings were eaten
      unweighed. The count to the gram is of 3,332 canisters: 6,665,774 g,
      which is 1,334,574 g above the ration and 1,774 g above the nominal
      2.0 kg (*her grams are the chapter's*, as *The margin* says). The
      nominal figure for those 3,332 is 1,332,800 g, and with the 28 it is
      the sheet's 1,344,000 g.
    - *Hours.* The sheet's 3,840 counts the still hour as the first of that
      evening's two free hours. S19E06C01 has the senior pilot fly that hour
      and the engineer make ten minutes of checks, so the chapter has 3,840
      less 1 h 10 min: 3,838 h 50 min.
    - *The berth.* The leg ends when the drive goes down at the end of the
      evening meal on day 950, and the hull is on its collar before midnight,
      so day 950 holds. The showing is in the forenoon of day 951 (day 296
      of 2840), a day past this sheet's table.
    Chosen for the chapters, beyond this sheet: each canister weighed
    sealed and again empty; the stores coming down every seventh day, with
    the first week of the leg already in the pantry; six canisters, not
    seven, opened on day 470, the day of the crossing (the sheet's count of
    the stay); the turnover entered in the duties log; the rotor left
    turning at the berth on the night of arrival and braked the next
    morning; and the approach to Knarrheim's collar flown on the jets, by
    eye. The season is complete. Still on no page: the voyage totals of the
    margin, and the ratio five for four.
  - Also chosen: the 35 AU and 3 AU that the ruled day counts are worked from,
    the thirty days at the far edge, and that a hauler carries one rotor and
    stops it at turnover.
- The survey vessel, its landing craft and its field javelin (J). **Three
  choices were ruled on 16 December 2026, (a) on each**
  (`intake-2026-12-16-measure-design.md`, #2895): the complement (four people
  and the made mind, the hull kept by the mind alone), the flight seats
  (Vantry up, Nakagawa down, each second to the other on an endorsement that
  is new), and the oxidiser (made from Lentane's air). Still chosen and
  his to amend: every mass, the 350 km orbit, the rotor's figures, the
  120-hour and 240-hour check intervals, and the field core's 1.5 t, which no
  page supports.
- The one-crew sublight survey vessel (K), 23 December 2026. How it gets home
  is RULED (a) the same day: fuel made from ice at the far end
  (`design-2026-12-23-half-abroad.md`, choice 1).
  Chosen and his to amend: every mass, the wheel's 110 m, the pellet's one
  part in four, the tanks full in 4274, and that the twelve change by need
  with no schedule. Opus has recomputed its sums. The works remain its weakest point.
- The modified supply hauler (L), 26 December 2026. Nothing in it is ruled,
  and none of it waits on an answer. Chosen and his to amend: the trade
  (Eden's own supply run), every mass, the 0.030 m/s², that nothing is spun,
  the layout and its lengths, the reading of *the aft compartment* as the
  pressurised hold, the instruments placed there, the two pressure volumes,
  the water carried where the cargo rides, and the sixty days of stores.
  Left open and not chosen: the distance from the ring to the threshold (a
  seam between `eden-space-habitat.md` and S00E07C02, with its sum in the
  sheet), how a hull lies at Eden's ring, the number of berths, and
  everything under *What this sheet keeps shut*. Opus has not yet checked
  the sums. The lore page `src/lore/constant-margin.md` carries none of the
  chosen figures.
- The Line Captain's ship (N), 27 December 2026. Nothing in it is ruled,
  and none of it waits on an answer. Chosen and his to amend: the two
  counter-turning rotors and their figures, the four houses, every mass,
  the 3.6 GW, the layout and its lengths, the storm cell, that the hull is
  fold-capable, four shuttles of three seats, the flight deck's place, and
  the 180 days of stores. Left open and not chosen: the crew's trades
  beyond the two the chapters fix, who flies a shuttle, whether the name
  was painted, whether the hull ever lay at a dock, and everything under
  *What this sheet keeps shut*. Opus has not yet checked the sums. The
  lore page `src/lore/sufficient-cause.md` carries none of the chosen or
  derived figures.
- The High Captain's command ship (O), 28 December 2026. Nothing in it is
  ruled, and none of it waits on an answer. Chosen and his to amend: the
  count of 54 and its split, the berths for 60, the two counter-turning
  rotors and their figures, the four houses and what each holds, the fixed
  shell, every mass, sheet N's plant in this hull, the layout and its
  lengths, the storm cell, the two courier cradles, the four boats, the two
  locks, the flight deck's place, the Council room's place, and the year of
  stores. Left open and not chosen: the class, whether the hull is
  fold-capable, how a session is hosted and how many sit, what the yard's
  note would change, the carrier of the theatre's relay, whether the hull
  has a systems mind, whether the name is painted, and everything under
  *What this sheet keeps shut*. Opus recomputed the sums the same day and they agree. The
  lore page `src/lore/fel-trohen.md` carries none of the chosen or derived
  figures.
- Whether these sheets become a lore page (*Hulls of the Record*, Technology)
  once he has ruled on the open items; until then they are planning.
