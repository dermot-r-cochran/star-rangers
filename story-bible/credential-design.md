# Credential design — how a Ranger's standing is proved where news is slow

Planning note; not rendered on the site. Written 3 December 2026 from three
decisions Dermot made that day, in a conversation about post-quantum
cryptography. A sibling of `starship-design.md` and `ecology-design.md`.
Drafted on Fable; the computed parts are for Opus to check. Every point is
marked **decided** (his words, quoted), **derived** (it follows from a page
cited by path, or from real cryptography applied to one) or **proposed** (a
choice that fits, his to overrule). Nothing here is canon, and nothing here is
written to `src/`.

**Verify before trusting.** On the day of writing, no page in `src/` or
`story-bible/` mentions cryptography, keys or signatures in this sense. This
is open ground, and a later page may have closed some of it.

---

## The three decisions

1. What happens on a distant world when a stolen Ranger signing key is
   revoked, but the revocation travels at courier pace: *"It stays trusted
   until the news arrives; keys expire quickly"*
2. Who renews short-lived keys on the frontier (the options were a stack of
   pre-issued keys, a regional issuer, or threshold signing): *"Threshold
   signing, with Planetary Representatives as signers"*
3. What a Ranger does in a sparse region while waiting on a renewal: *"They
   act under the expired key, logged for review"*

## What a key attests, and what it does not

**Derived.** Every corps but the Frontier Corps *"holds authority over Rangers
and over Ranger certifications and nothing outside them"*, and the charter
gives no jurisdiction on planets
(`src/lore/star-rangers-command-hierarchy.md`, *The Provost Track, and What
the Rangers Are Not*; `src/lore/planetary-liaisons-and-recruiters.md`). So a
Ranger's signing key attests exactly two things: that the holder is a Ranger
in standing, and which certifications she holds. A signed finding, reading or
log entry says *a certified Ranger stands behind this*. It never commands
anyone outside the Corps. A world, a bureau or a courier that checks the
signature is choosing to rely on it, and may decline. The key carries
standing, never jurisdiction.

## The real cryptography underneath

**Derived, from our own century.** Shor's algorithm, run on a large quantum
computer, breaks RSA, elliptic-curve and Diffie-Hellman cryptography. The
replacements standardised by NIST in August 2024 are ML-KEM (FIPS 203, key
exchange), ML-DSA (FIPS 204, signatures) and SLH-DSA (FIPS 205, hash-based
signatures). All three are *computationally* secure: they rest on problems
believed hard, and a future algorithm could break them.
*Information-theoretic* security does not depend on any such belief. Quantum
key distribution offers it, but a link reaches hundreds of kilometres in
fibre and a few thousand by satellite, and it cannot run between stars. The
one-time pad offers it too, and a pad can be carried by courier. It is the
only protection that no later algorithm can undo.

Three practices matter here.

- **Short-lived credentials** are today's answer to slow revocation. If a
  revocation notice cannot be relied on to arrive, the credential is made to
  expire soon and is renewed often. Decision 1 is this practice.
- **Threshold signatures.** A signing key is split into *n* shares, and any
  *k* holders can each produce a partial signature, independently and without
  meeting. Any *k* partials combine into one ordinary signature. Fewer than
  *k* yield nothing. Decision 2 is this practice.
- **Archival re-signing.** A long-lived signature is periodically
  re-timestamped under a newer scheme before the old one weakens (RFC 4998,
  evidence records).

**An assumption, stated as one.** Post-quantum threshold signatures are a
research area in our time. Lattice schemes are making progress, and
hash-based schemes barely support thresholds at all. This note assumes the
problem is solved by 2826 UCSD. That is plausible over eight centuries, and it
is still an assumption.

## How far the mathematics reaches

**Decided** (Dermot, 3 December 2026, verbatim, after approving the design above): *"The mathematics behind Cryptography would be universal up to the mathematical regime of a Metawright"*

**Derived.** The record already puts the line there. Each Metawright settles its own system of mathematical axioms within its conceptual realm, and the widest scope physics can have is one such mathematical regime (`src/lore/five-layers.md`; `src/lore/the-scope-of-physical-law.md`). Applied to cryptography, the decision separates three things that are usually run together:

| Layer | Settled by | How far it holds |
|---|---|---|
| The theorems: a one-time pad is unbreakable; a scheme's security reduces to a lattice problem | The Metawright's axioms | Across the whole mathematical regime, Counterpane included |
| The machines: which kinds of computer can be built at all | Physics, within *The Scope of Physical Law* | Only as far as that physics holds, which can be less than one archecluster |
| Whether a scheme is safe: the theorem against the attacker's best machine | Both together | Only where both hold |

Three consequences follow.

- **Only information-theoretic security holds wherever the mathematics holds.** A one-time pad's guarantee is a theorem of probability with no machine in it. The courier-carried pad is therefore the only scheme whose security reaches across a whole Metawright's regime.
- **Computational security is local to a physics.** A signature scheme like ML-DSA is secure against the machines a given physics permits. Counterpane is the worked case: *"Quantum computers certified here don't work there"* (`src/lore/counterpane-archecluster.md`). Every theorem about a scheme stays true there. What changes is which machines an attacker could build. The record does not say what a machine built to Counterpane's arithmetic could do, so it does not say whether a given computational scheme is weaker or stronger there. A credential that crosses into another archecluster therefore carries the theorems with it, not its guarantee.
- **Across a Metawright boundary nothing is assumed.** Another conceptual realm may settle different axioms, so neither the theorems nor the security of any scheme can be carried across. Nothing in the record has crossed such a boundary, so this asserts no event; it only marks the limit.

**Decided** (Dermot, 3 December 2026, verbatim): *"Counterpane's correlations are stronger than quantum"*. Recorded on the lore page as an extension (`src/lore/counterpane-archecluster.md`, *The Other Kernel*). It fixes which way the difference runs, and the page already says that no signal travels faster than transit there. **Derived** for key exchange across that boundary:

- **Key exchange whose proof rests on quantum correlations being bounded fails there.** Device-independent quantum key distribution proves a key private because nothing can be more correlated than quantum mechanics allows. In Counterpane something is.
- **Key exchange proved from no-signalling alone holds there.** Such proofs (Barrett, Hardy and Kent, 2005) assume only that correlations carry no signal, which the page states for Counterpane.
- **The one-time pad holds there**, as everywhere in the regime.

**Derived, for the page's own wording.** *"A different composition rule, not a looser one"* still stands. In the best-studied theory with stronger-than-quantum correlations, entanglement swapping is impossible (Short, Popescu and Gisin, 2006) and every reversible operation is trivial (Gross, Müller, Colbeck and Dahlsten, 2010). Stronger correlations come with poorer dynamics, which fits the page's line that a machine fast here is *"merely expensive"* there. The record asserts no particular theory for Counterpane; the citation shows only that the combination is consistent.

For the design above this changes nothing in settled space. Every Ranger credential is issued and checked within one archecluster and one physics. It does bound any future question about credentials carried by fold transit to another archecluster: they would need re-issuing there, or would rest on courier-carried pads alone.

### A second discrepant archecluster, weaker than ours

**Decided** (Dermot, 3 December 2026, verbatim): *"Weaker-than-quantum correlations in a different archecluster"*. Then, on how it fits the record: *"It is a question of what year in which the second archecluster was discovered"*. Asked to choose a year, he answered: *"Option 1, after 2837 with the year open"*.

So a second archecluster exists whose correlations are **weaker** than our kernel's, the mirror of Counterpane. It is **discovered after 2837 UCSD**, the latest story date published on the day of writing. The year stays open until a chapter needs it. Until then nobody in the record knows of it, and no Archive page may hold it.

**Derived, for the published record.** Two pages say Counterpane is *the one other archecluster* the record has surveyed (`src/lore/counterpane-archecluster.md`, and the sentence on meta-dimensional observation that names it). Both stay true for every published date. When the chapter that discovers the second archecluster lands, both are revised to call Counterpane *the first*, with a `revised_by` naming that chapter. That is a revision under the revelation rule, not a contradiction. Fold reach is not established. Counterpane is reachable because it shares our Formwright and formtype, and whether the second archecluster does is open.

**Proposed, and open: which weaker kernel.** There are two real-world candidates, and the choice can wait for the chapter.

- **(a) A real-number kernel.** It agrees with ours on every two-party Bell test, but it cannot reach some correlations in networks of independent sources, which is the class of experiment in which Counterpane was found. Quantum computation there is close to ours, so Shor-style attacks still work. It would be found the way Counterpane was, by a residual in a three-source calibration, this time running short instead of over.
- **(b) A classical-like kernel**, with no Bell violation at all but still with no-cloning. Quantum computers lose their advantage there, so the old public-key schemes are safe again. No device-independent key exchange is possible.

**Derived for the ladder** (`How far the mathematics reaches`, above). The one-time pad holds in both, as it does everywhere in the regime. Key exchange proved from no-signalling alone holds in both, provided no-signalling holds there, which is not established. Device-independent key exchange holds in (a) only where the network correlations it relies on are not among those the kernel cannot reach. In (b) it is impossible.

## The design

**Proposed, as the plainest reading of the three decisions.**

- A Ranger's key is valid for a fixed lifetime *L* and names its expiry date.
  Dates are checkable everywhere: clock differences are *"a few seconds a
  year, corrected as routine"* (`src/lore/ftl-mechanics.md`, the `plain:`
  line), which is nothing against a lifetime counted in days.
- Each region has one issuing key, split among its *n* Planetary
  Representatives. A renewal is valid when any *k* of them have signed. A
  verifier needs only the region's one public key.
- A revocation is a signed notice carried by courier. A world that has not
  received it goes on trusting the key until the key expires (decision 1).
- A Ranger whose renewal has not arrived keeps working. Every act under the
  expired key is logged, and marked as made under an expired key, for review
  (decision 3). Whoever relies on such an act knows it is provisional.

**Signing renewals is a new duty for Planetary Representatives.** The record
gives them three roles: liaison, representative and recruiter
(`planetary-liaisons-and-recruiters.md`). This adds a fourth. It is an
extension, and it is named here as a choice. It fits what the record already
says of them. They are serving Rangers, so signing a Ranger's standing sits
inside the Corps' own authority and exercises nothing on the world they live
on. They hold a standing *"for forty years or more"*, each on a different
world, each trusted *"without a chain of command standing behind them"*. The
representative role already includes *"courier-of-last-resort arrangements"*.
A stolen issuing power would need *k* thefts on *k* worlds.

**The link to the theme, stated once.** The expired-key rule is graded trust.
An expired key is partial evidence, relied on in proportion and checked later,
which is the middle rung of `src/codex/standing-claims.md`. A thief who says
*awaiting renewal* is telling a lie, and the review exists to expose it. The
review is no repeatable remedy: it finds the lie afterwards, by courier, and
what was done under it has still been done.

## The computed parts

**The pace.** `src/lore/ftl-mechanics.md`, line 34, *Range and Pace*:
*"Averaged over a route's recurrence windows, a harmonic corridor advances a
vessel on the order of one light-year per day... The figure is close to a
ceiling, not a floor."* `src/lore/civilisation-comparison.md` (*Natural
Limits of Reach*) rules folds out as a faster network. So news crosses *d*
light-years in **at least *d* days**, and usually more. Every figure below is
a minimum.

**Renewal latency.** Let *d(k)* be the distance to the *k*-th nearest
Representative.

- If Representatives sign on a fixed schedule without being asked, the
  latency is one way: *d(k)* ÷ 1 ly/day = *d(k)* days.
- If the Ranger must ask first, it is a round trip: 2 × *d(k)* days.

**Worked example.** Assume 3-of-5, with the third-nearest Representative 15
light-years from the Ranger.

- One way: 15 ÷ 1 = **15 days**. Round trip: 2 × 15 = **30 days**.
- The Ranger must request no later than 30 days before expiry. If corridors
  run at half the ceiling, that becomes 2 × 15 ÷ 0.5 = **60 days**.
- Availability: renewal survives *n* − *k* = 5 − 3 = **2** Representatives
  being unreachable.
- Compromise: forging a renewal needs *k* = **3** shares.

**Exposure to a stolen key.** A world *d* light-years from where the
revocation was issued learns of it after at least *d* days. The key dies at
expiry regardless. So the exposure at that world is at most min(*d*, *R*)
days, where *R* is the lifetime remaining at the theft, and never more than
*L*. With *L* = 90 days (an illustration, not a proposal), a world 40
light-years away is exposed for at most 40 days, and a world 200 light-years
away for at most 90: beyond *L* light-years the revocation always arrives
after the key is already dead. Expiry, not revocation, protects the far
worlds.

**The tension.** *L* must exceed the round trip, 2 × *d(k)* days, or every
Ranger in the region is permanently expired. A short *L* limits a thief; a
long *L* suits a sparse region. Decision 3 is what lets *L* stay short where
Representatives are far apart.

## Not established

How many Representatives any region has, or how far apart they are. Whether
confidential traffic uses courier-carried pads. Whether the Archive re-signs
its holdings. Whether any chapter will ever show any of this.

## Open questions, as choices

1. **The threshold.** (a) One *k*-of-*n* Corps-wide. (b) **Set per region by
   how many Representatives it has, with a Corps-wide floor of *k* = 2 —
   recommended**, since density differs by orders of magnitude.
2. **Key lifetime.** (a) One figure Corps-wide. (b) **A multiple of the
   region's own round trip, 2 × *d(k)* — recommended.** (c) Leave unstated
   until a chapter needs a number.
3. **Who reviews the expired-key log.** (a) **The Ranger's own corps chapter
   as routine, with the Provost Corps where conduct is disputed —
   recommended**; *"confirming a Ranger's conduct in a disputed incident"* is
   already the Chief Provost's work. (b) The Provost Corps for every entry.
4. **What an expired key may do.** (a) Everything, logged. (b) **Everything
   the Ranger's certifications cover, logged, except signing another person's
   credential or renewal — recommended.** (c) Only acts that cannot wait.
5. **Other peoples' institutions.** (a) The same scheme. (b) **Not
   established; each keeps its own, and the Corps' keys are the Corps' alone
   — recommended.**
6. **Does this reach a public page?** (a) A lore page now. (b) **Nothing in
   `src/` until a chapter needs it — recommended**, as with the other design
   notes.
