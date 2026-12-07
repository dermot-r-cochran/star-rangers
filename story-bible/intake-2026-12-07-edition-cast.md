# Intake: a chapter carries its cast, and links to left-out pages — 7 December 2026

**Status.** Built and in a pull request. Engine change, no canon moves.

## His words

> if an edition includes a chapter than mentions a character then it should also include that character
> https://starquest.site/seasons/s04/e00/s04e00c01/

> make sure each edition is readable in isolation

> There is almost no point showing the dotted line link that goes nowhere - unless it offers an optional link to the main site.

## How it was read

- **The fault.** starquest.site carried S04E00C01 by its `orbital-five-o` tag but rendered two of its three witnesses, Tissadelle Shepherd and Zoe Smith, as placeholders. The same gap was on every narrowed edition: young-star-rangers, pets, the-told and the fellowship-archive codex site.
- **"Mentions"** means a witness (`povs:` or a `::: pov` block) or a link to the character's page, the two signals `scripts/extract-characters.js` already reads. A name in prose with neither is not counted. A witness or link inside a `::: pov` block gated above the build's tier does not count on that build.
- **One hop, not a closure.** The rule is seeded only from chapters an edition carries by its own filters. A character carried this way does not carry further pages. Following every link onward was measured first: it takes starquest from 101 pages to about 745, and still to about 570 when only reference pages are followed, because the lore is densely linked. That would undo the lower tiers being chosen page by page, the children's glossary's *one hop, not a closure*, and the codex site's narrowness. Whether the lower tiers should go further is left to him (see the PR).
- **Pages added.** starquest +2, young-star-rangers +1, pets +4, the-told +4, fellowship-archive +2. The general and contemplative editions already carried every character page. On pets and the-told, Tissadelle's page then linked three glossary entries those editions left out (*Telearch*, *Slipwave*, *Xenomusicology*). All three already had `plain:` lines, so each took the children's tier tag, `undercover-pets.com`, under the children's-glossary rule.
- **Readable in isolation.** For this change that means no edition carries a chapter whose cast it leaves out. `test/chapter-cast.test.js` checks it for every edition, with its own reading of the chapters. Links from other carried pages (lore, Codex, character pages) to pages an edition leaves out remain, and are now handled by the next point rather than by carrying more.
- **The dotted link.** Read as two cases, matching the placeholder's existing rule. On an edition whose placeholder may link to another domain, a link to a left-out page now stays a link, straight to the page on the domain that carries it (the full record, or a gated thread's home), with a small arrow and a title naming the domain. On the children's editions, whose placeholder deliberately has no cross-domain link, the name is plain text with no dotted underline and no hint. This narrows the 2026-10-09 choice (links to left-out pages rendered as plain text) to the children's tier.
