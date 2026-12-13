# Style review queue: machine-prose tells

Planning note; not rendered on the site. Started 8 December 2026. Dermot asked whether the story, openly AI-crafted, would *otherwise* show patterns a detector would catch, and then asked for every chapter to be put on a review queue.

**What a review is.** A style-critic phrase pass (the `style-critic` skill, section 6). The pass varies a habit and invents nothing. It never reopens tone and never rewrites a passage, because the voice of published prose is approved. Anything distinctive stays. Settled repairs land as one small PR per chapter. Changing a fact counts as canon, so it goes to Dermot instead. Since 11 December 2026 each review's PR also adds the chapter's three *What lands* lines to `what-lands.md`, quoted as they stand after the PR's edits.

**The order.** Chapters of 200 words or more, ranked by a tell score. The score adds up the positive z-scores, measured against all chapters, for these habits: the dash, sentences opening *Not*, *not X, but Y*, *it is not*, -ly adverbs, matched short sentence pairs and runs of three short fragments. It tells the reviewer where to look first; it is not a verdict on any chapter. Ranked from `origin/main` on 8 December 2026 with `style-critic/scripts/tell-rank.py`.

**Reading level by viewpoint.** Each pass checks the chapter's grade against its tier (the lowest tier any edition shows its season at). Dermot's ruling of 8 December 2026 (*"Yes, general range"*): a POV section whose viewpoint is an adult official, such as Calloway or Larsen in Undercover Pets, is held to the general band (5–9), not to its season's children's band. A section in the season's own viewpoint keeps the season's tier.

**Status.** Each row starts as `queued`. It becomes `reviewed — no change`, or the number of the PR that landed the repairs.

| # | chapter | words | tell score | leading tells | status |
|---|---|---|---|---|---|
| 1 | s01e02c02 | 1167 | 15.1 | not_x_but, ly, not_open | #2424 |
| 2 | s01e00c00 | 688 | 12.9 | not_x_but, not_open, dash | #2425 |
| 3 | s05e06c02 | 961 | 12.7 | ly, not_x_but, not_open | #2426 |
| 4 | s01e03c01 | 1271 | 9.7 | not_open, ly, dash | #2428 |
| 5 | s01e02c01 | 802 | 9.6 | not_x_but, frag3, dash | #2430 |
| 6 | s00e01c01 | 1046 | 9.0 | not_x_but, not_open, ly | #2432 |
| 7 | s11e01c01 | 1814 | 8.6 | not_open, not_x_but, pair | #2434 |
| 8 | s08e01c01 | 1453 | 8.2 | dash, not_x_but, not_open | #2439 |
| 9 | s00e03c02 | 1002 | 7.8 | not_x_but, ly, not_open | #2442 |
| 10 | s10e01c02 | 1124 | 7.7 | not_open, dash, pair | #2443 |
| 11 | s01e01c02 | 1285 | 7.6 | not_x_but, not_open, dash | #2445 |
| 12 | s03e01c02 | 1010 | 7.3 | ly, not_open, dash | #2448 |
| 13 | s12e01c01 | 2042 | 7.2 | pair, it_is_not | #2450 |
| 14 | s07e01c02 | 1180 | 7.2 | dash, ly, pair | #2451 |
| 15 | s10e01c05 | 1326 | 7.1 | pair, not_open | #2453 |
| 16 | s05e01c01 | 1301 | 6.8 | dash, pair, ly | #2454 |
| 17 | s03e01c01 | 945 | 6.8 | ly, dash, it_is_not | #2455 |
| 18 | s01e03c04 | 2451 | 6.8 | not_x_but, ly | #2457 |
| 19 | s10e01c01 | 1090 | 6.5 | not_x_but, not_open, it_is_not | #2458 |
| 20 | s11e01c02 | 2875 | 6.2 | pair, not_open | #2459 |
| 21 | s02e03c02 | 1732 | 6.1 | dash, not_open | #2460 |
| 22 | s16e04c01 | 3954 | 6.0 | frag3, pair | reviewed — no change |
| 23 | s04e01c01 | 1563 | 5.9 | dash, ly, pair | #2462 |
| 24 | s01e00c01 | 903 | 5.9 | dash, pair | #2463 |
| 25 | s14e06c01 | 2693 | 5.7 | pair, frag3 | reviewed — no change |
| 26 | s09e01c03 | 1637 | 5.6 | it_is_not, pair | #2466 |
| 27 | s02e01c03 | 1646 | 5.6 | ly, not_x_but | #2467 |
| 28 | s04e00c01 | 1778 | 5.5 | not_x_but, dash | #2468 |
| 29 | s01e02c04 | 1193 | 5.5 | not_x_but, dash, ly | #2470 |
| 30 | s15e07c01 | 3681 | 5.5 | dash, pair, not_open | #2472 |
| 31 | s02e03c03 | 1533 | 5.3 | dash, not_open | #2474 |
| 32 | s07e01c03 | 2239 | 5.2 | not_x_but, dash | #2475 |
| 33 | s01e03c05 | 3262 | 5.0 | not_x_but, it_is_not | #2476 |
| 34 | s12e04c01 | 2240 | 5.0 | frag3, it_is_not | reviewed — no change |
| 35 | s02e04c01 | 1555 | 5.0 | dash, not_open | #2480 |
| 36 | s06e01c03 | 1303 | 4.9 | dash, ly | #2481 |
| 37 | s16e02c02 | 2976 | 4.8 | frag3, pair | reviewed — no change |
| 38 | s01e02c05 | 1131 | 4.8 | ly, dash | #2483 |
| 39 | s11e06c01 | 2092 | 4.8 | frag3, not_open | reviewed — no change |
| 40 | s15e07c02 | 2733 | 4.8 | frag3, not_x_but | reviewed — no change |
| 41 | s11e04c01 | 2002 | 4.7 | frag3 | reviewed — no change |
| 42 | s03e02c03 | 1938 | 4.6 | it_is_not, not_open | #2488 |
| 43 | s02e02c01 | 2341 | 4.6 | dash, ly | #2489 |
| 44 | s05e06c01 | 1803 | 4.6 | dash, ly | #2490 |
| 45 | s11e01c03 | 2533 | 4.5 | not_open, it_is_not | reviewed — no change |
| 46 | s11e03c01 | 2231 | 4.5 | not_open, frag3 | reviewed — no change |
| 47 | s00e02c02 | 1335 | 4.5 | ly, dash | #2494 |
| 48 | s14e05c01 | 2347 | 4.4 | frag3, pair | reviewed — no change |
| 49 | s10e01c03 | 1495 | 4.4 | it_is_not | reviewed — no change |
| 50 | s06e04c01 | 2255 | 4.3 | frag3, pair | reviewed — no change |
| 51 | s02e05c01 | 1511 | 4.1 | dash, pair | #2500 |
| 52 | s15e05c01 | 1974 | 4.0 | dash | #2501 |
| 53 | s07e01c01 | 1343 | 4.0 | dash, ly | #2502 |
| 54 | s01e01c01 | 1323 | 4.0 | ly, dash | #2503 |
| 55 | s09e06c01 | 1989 | 3.9 | frag3, it_is_not | reviewed — no change |
| 56 | s14e02c01 | 2792 | 3.8 | it_is_not | reviewed — no change |
| 57 | s08e06c01 | 2335 | 3.8 | frag3, pair | reviewed — no change |
| 58 | s16e01c02 | 2197 | 3.8 | it_is_not, frag3 | reviewed — no change |
| 59 | s00e03c01 | 1734 | 3.8 | ly, not_open | #2508 |
| 60 | s01e00c04 | 2383 | 3.8 | dash | #2509 |
| 61 | s11e02c03 | 1998 | 3.7 | not_x_but | reviewed — no change |
| 62 | s09e01c04 | 1044 | 3.7 | pair, not_open, it_is_not | reviewed — no change |
| 63 | s06e03c01 | 2688 | 3.7 | pair, not_x_but | reviewed — no change |
| 64 | s12e01c02 | 2276 | 3.7 | pair, not_x_but | reviewed — no change |
| 65 | s13e02c01 | 2500 | 3.6 | it_is_not | reviewed — no change |
| 66 | s10e02c01 | 2236 | 3.5 | pair, not_open | reviewed — no change |
| 67 | s14e04c01 | 2503 | 3.5 | frag3 | reviewed — no change |
| 68 | s14e01c04 | 3029 | 3.5 | it_is_not | reviewed — no change |
| 69 | s02e13c01 | 2560 | 3.5 | frag3 | reviewed — no change |
| 70 | s05e05c01 | 2756 | 3.4 | not_x_but | reviewed — no change |
| 71 | s00e02c01 | 1107 | 3.4 | ly | #2534 |
| 72 | s11e05c01 | 2310 | 3.3 | frag3 | reviewed — no change |
| 73 | s01e00c03 | 1329 | 3.3 | ly, dash | #2537 |
| 74 | s12e02c03 | 2340 | 3.3 | it_is_not | reviewed — no change |
| 75 | s02e01c02 | 1802 | 3.2 | ly | #2541 |
| 76 | s01e00c13 | 1581 | 3.2 | it_is_not, pair | reviewed — no change |
| 77 | s13e05c01 | 2589 | 3.1 | it_is_not, frag3 | reviewed — no change |
| 78 | s15e06c02 | 3321 | 3.1 | pair | reviewed — no change |
| 79 | s12e01c04 | 2367 | 3.1 | pair, not_open | reviewed — no change |
| 80 | s10e01c04 | 1388 | 3.1 | it_is_not | reviewed — no change |
| 81 | s00e01c02 | 1293 | 3.0 | ly, dash | #2549 |
| 82 | s14e02c02 | 3338 | 3.0 | pair | reviewed — no change |
| 83 | s02e06c01 | 2389 | 3.0 | it_is_not | #2551 |
| 84 | s14e01c03 | 3055 | 2.9 | frag3 | reviewed — no change |
| 85 | s12e02c01 | 2350 | 2.9 | frag3 | reviewed — no change |
| 86 | s04e02c02 | 2420 | 2.8 | it_is_not, not_x_but | #2555 |
| 87 | s16e02c01 | 2765 | 2.8 | pair, frag3 | #2556 |
| 88 | s02e01c01 | 1772 | 2.8 | ly | #2557 |
| 89 | s16e01c01 | 2593 | 2.8 | it_is_not | reviewed — no change |
| 90 | s12e03c01 | 2521 | 2.8 | not_open | reviewed — no change |
| 91 | s12e01c05 | 2136 | 2.8 | not_open, frag3 | reviewed — no change |
| 92 | s16e05c01 | 4063 | 2.7 | frag3, pair | reviewed — no change |
| 93 | s03e01c04 | 2557 | 2.7 | it_is_not | #2562 |
| 94 | s08e07c01 | 2272 | 2.7 | pair | reviewed — no change |
| 95 | s14e03c01 | 2926 | 2.6 | frag3, not_open | #2564 |
| 96 | s14e02c03 | 3294 | 2.6 | frag3 | reviewed — no change |
| 97 | s08e03c01 | 2871 | 2.6 | it_is_not, dash | #2566 |
| 98 | s01e00c02 | 990 | 2.5 | not_open | reviewed — no change |
| 99 | s03e01c03 | 1271 | 2.5 | ly | #2568 |
| 100 | s09e08c02 | 2852 | 2.5 | pair | reviewed — no change |
| 101 | s16e07c02 | 3110 | 2.5 | frag3 | reviewed — no change |
| 102 | s12e02c02 | 2271 | 2.4 | it_is_not | #2572 |
| 103 | s01e02c03 | 1097 | 2.4 | ly, not_open | reviewed — no change |
| 104 | s04e02c01 | 2168 | 2.4 | ly, dash | #2576 |
| 105 | s05e06c03 | 3649 | 2.3 | - | #2577 |
| 106 | s16e06c01 | 2637 | 2.3 | frag3 | reviewed — no change |
| 107 | s00e07c02 | 2503 | 2.3 | pair | reviewed — no change |
| 108 | s06e01c02 | 810 | 2.3 | ly | reviewed — no change |
| 109 | s09e03c01 | 1898 | 2.2 | it_is_not | reviewed — no change |
| 110 | s07e03c01 | 2007 | 2.2 | pair | reviewed — no change |
| 111 | s16e03c01 | 3280 | 2.1 | it_is_not | reviewed — no change |
| 112 | s14e01c01 | 2636 | 2.1 | not_open | reviewed — no change |
| 113 | s14e07c02 | 3154 | 2.1 | it_is_not | reviewed — no change |
| 114 | s11e01c04 | 2568 | 2.1 | pair | reviewed — no change |
| 115 | s03e02c01 | 1469 | 2.0 | it_is_not | #2592 |
| 116 | s02e03c01 | 2248 | 2.0 | dash | #2593 |
| 117 | s06e05c01 | 2092 | 1.9 | - | #2608 |
| 118 | s10e01c07 | 1232 | 1.9 | not_open | #2610 |
| 119 | s04e01c02 | 2665 | 1.8 | not_open | #2612 |
| 120 | s11e02c01 | 2199 | 1.8 | - | #2613 |
| 121 | s14e07c01 | 3124 | 1.8 | frag3 | reviewed — no change |
| 122 | s05e04c01 | 2588 | 1.8 | - | #2615 |
| 123 | s09e05c01 | 2128 | 1.8 | frag3 | #2616 |
| 124 | s01e03c02 | 2195 | 1.8 | - | #2617 |
| 125 | s01e03c03 | 2144 | 1.7 | - | #2618 |
| 126 | s12e07c02 | 2088 | 1.7 | it_is_not | reviewed — no change |
| 127 | s12e01c03 | 2180 | 1.7 | not_open | reviewed — no change |
| 128 | s04e07c01 | 2307 | 1.7 | pair | reviewed — no change |
| 129 | s10e01c06 | 1394 | 1.7 | pair | reviewed — no change |
| 130 | s10e07c02 | 1833 | 1.7 | not_open | reviewed — no change |
| 131 | s02e12c01 | 2961 | 1.7 | frag3 | reviewed — no change |
| 132 | s02e10c01 | 3710 | 1.6 | - | #2629 |
| 133 | s06e06c01 | 2869 | 1.6 | pair | reviewed — no change |
| 134 | s09e02c01 | 2349 | 1.6 | it_is_not | reviewed — no change |
| 135 | s12e06c01 | 2113 | 1.5 | frag3 | #2634 |
| 136 | s09e07c01 | 2108 | 1.5 | not_x_but | #2635 |
| 137 | s11e01c05 | 2019 | 1.5 | it_is_not | reviewed — no change |
| 138 | s01e06c01 | 3075 | 1.4 | - | reviewed — no change |
| 139 | s09e04c01 | 2250 | 1.4 | pair | #2639 |
| 140 | s07e04c01 | 2281 | 1.4 | - | reviewed — no change |
| 141 | s06e02c01 | 2153 | 1.4 | - | #2642 |
| 142 | s07e06c01 | 1974 | 1.4 | - | reviewed — no change |
| 143 | s10e05c01 | 2179 | 1.3 | pair | #2644 |
| 144 | s09e01c02 | 1446 | 1.3 | it_is_not | #2646 |
| 145 | s04e03c01 | 2743 | 1.2 | not_x_but | #2648 |
| 146 | s01e01c04 | 1353 | 1.2 | - | #2649 |
| 147 | s03e07c01 | 2720 | 1.2 | pair | #2651 |
| 148 | s08e02c01 | 2371 | 1.2 | - | reviewed — no change |
| 149 | s12e05c01 | 2452 | 1.2 | - | reviewed — no change |
| 150 | s12e07c01 | 2732 | 1.1 | - | reviewed — no change |
| 151 | s11e07c01 | 2920 | 1.1 | - | reviewed — no change |
| 152 | s13e08c03 | 2492 | 1.1 | - | reviewed — no change |
| 153 | s01e00c05 | 1991 | 1.1 | - | #2660 |
| 154 | s10e07c01 | 2091 | 1.1 | it_is_not | #2661 |
| 155 | s04e00c02 | 2512 | 1.1 | - | #2662 |
| 156 | s13e06c01 | 2825 | 1.1 | - | #2665 |
| 157 | s02e09c01 | 2166 | 1.1 | - | #2666 |
| 158 | s02e07c01 | 1734 | 1.1 | - | #2667 |
| 159 | s09e01c05 | 2300 | 1.0 | - | #2669 |
| 160 | s07e07c02 | 2363 | 1.0 | pair | #2672 |
| 161 | s03e06c01 | 2184 | 1.0 | - | reviewed — no change |
| 162 | s13e08c01 | 2551 | 1.0 | - | #2678 |
| 163 | s01e03c06 | 3046 | 1.0 | - | #2680 |
| 164 | s01e00c11 | 1945 | 0.9 | - | reviewed — no change |
| 165 | s17e05c01 | 4144 | 0.9 | - | reviewed — no change |
| 166 | s00e07c01 | 2288 | 0.9 | - | reviewed — no change |
| 167 | s12e01c06 | 2200 | 0.9 | - | reviewed — no change |
| 168 | s10e03c01 | 2157 | 0.9 | - | #2689 |
| 169 | s03e05c01 | 2307 | 0.8 | - | reviewed — no change |
| 170 | s03e02c02 | 2425 | 0.8 | - | reviewed — no change |
| 171 | s10e06c01 | 2045 | 0.8 | - | reviewed — no change |
| 172 | s13e01c01 | 2465 | 0.8 | - | #2693 |
| 173 | s08e01c02 | 2165 | 0.8 | - | reviewed — no change |
| 174 | s04e05c01 | 2718 | 0.7 | - | reviewed — no change |
| 175 | s01e00c09 | 2103 | 0.7 | - | #2699 |
| 176 | s06e01c01 | 1365 | 0.7 | - | #2700 |
| 177 | s03e01c05 | 2606 | 0.7 | - | #2701 |
| 178 | s15e04c01 | 2676 | 0.6 | - | reviewed — no change |
| 179 | s15e03c01 | 2111 | 0.6 | - | reviewed — no change |
| 180 | s13e04c01 | 2944 | 0.6 | - | #2705 |
| 181 | s08e04c01 | 2876 | 0.6 | - | reviewed — no change |
| 182 | s13e08c02 | 2521 | 0.5 | - | reviewed — no change |
| 183 | s01e05c01 | 3202 | 0.5 | - | reviewed — no change |
| 184 | s11e07c02 | 2474 | 0.5 | - | #2711 |
| 185 | s04e07c02 | 2100 | 0.5 | - | reviewed — no change |
| 186 | s08e08c01 | 2828 | 0.5 | - | #2713 |
| 187 | s11e02c02 | 1799 | 0.5 | - | #2714 |
| 188 | s01e00c10 | 2157 | 0.5 | - | #2715 |
| 189 | s01e00c07 | 3137 | 0.4 | - | #2716 |
| 190 | s01e01c03 | 1942 | 0.4 | - | #2717 |
| 191 | s09e01c01 | 1489 | 0.4 | - | #2719 |
| 192 | s16e07c01 | 3202 | 0.4 | - | #2724 |
| 193 | s15e02c01 | 2008 | 0.4 | - | reviewed — no change |
| 194 | s01e04c02 | 2285 | 0.4 | - | reviewed — no change |
| 195 | s15e01c01 | 2295 | 0.4 | - | #2728 |
| 196 | s13e07c02 | 2338 | 0.3 | - | #2731 |
| 197 | s13e03c01 | 2584 | 0.3 | - | #2732 |
| 198 | s01e00c06 | 2750 | 0.3 | - | #2733 |
| 199 | s02e08c01 | 1716 | 0.3 | - | #2735 |
| 200 | s13e02c02 | 2432 | 0.3 | - | #2741 |
| 201 | s00e05c01 | 2289 | 0.3 | - | #2744 |
| 202 | s07e07c01 | 1856 | 0.3 | - | reviewed — no change |
| 203 | s01e02c00 | 817 | 0.3 | - | reviewed — no change |
| 204 | s04e06c01 | 2214 | 0.2 | - | reviewed — no change |
| 205 | s04e04c01 | 2781 | 0.2 | - | #2750 |
| 206 | s09e08c01 | 2251 | 0.2 | - | reviewed — no change |
| 207 | s09e07c02 | 2207 | 0.2 | - | #2752 |
| 208 | s03e03c02 | 2563 | 0.2 | - | reviewed — no change |
| 209 | s02e11c01 | 2581 | 0.2 | - | #2754 |
| 210 | s07e05c01 | 2592 | 0.2 | - | reviewed — no change |
| 211 | s00e02c03 | 1464 | 0.2 | - | #2756 |
| 212 | s05e00c01 | 2316 | 0.2 | - | #2757 |
| 213 | s01e04c01 | 2648 | 0.1 | - | #2758 |
| 214 | s08e05c01 | 2811 | 0.1 | - | reviewed — no change |
| 215 | s07e02c01 | 1820 | 0.1 | - | reviewed — no change |
| 216 | s14e01c02 | 2689 | 0.1 | - | reviewed — no change |
| 217 | s03e03c01 | 2202 | 0.1 | - | #2763 |
| 218 | s03e02c04 | 1966 | 0.1 | - | #2764 |
| 219 | s06e07c01 | 2585 | 0.1 | - | reviewed — no change |
| 220 | s15e06c01 | 3802 | 0.0 | - | reviewed — no change |
| 221 | s03e04c01 | 2628 | 0.0 | - | reviewed — no change |
| 222 | s17e04c01 | 3911 | 0.0 | - | reviewed — no change |
| 223 | s17e03c01 | 4620 | 0.0 | - | reviewed — no change |
| 224 | s17e02c01 | 3602 | 0.0 | - | reviewed — no change |
| 225 | s17e01c01 | 3298 | 0.0 | - | reviewed — no change |
| 226 | s13e07c01 | 2710 | 0.0 | - | #2772 |
| 227 | s13e01c02 | 2226 | 0.0 | - | reviewed — no change |
| 228 | s10e04c01 | 2107 | 0.0 | - | reviewed — no change |
| 229 | s07e01c04 | 1265 | 0.0 | - | #2775 |
| 230 | s06e00c01 | 2800 | 0.0 | - | reviewed — no change |
| 231 | s05e03c01 | 2790 | 0.0 | - | reviewed — no change |
| 232 | s05e02c01 | 2694 | 0.0 | - | reviewed — no change |
| 233 | s05e00c03 | 2205 | 0.0 | - | reviewed — no change |
| 234 | s05e00c02 | 2569 | 0.0 | - | #2780 |
| 235 | s04e03c02 | 2462 | 0.0 | - | #2781 |
| 236 | s01e00c12 | 2313 | 0.0 | - | reviewed — no change |
| 237 | s01e00c08 | 2792 | 0.0 | - | reviewed — no change |
| 238 | s00e06c01 | 2510 | 0.0 | - | reviewed — no change |
| 239 | s00e04c01 | 2509 | 0.0 | - | reviewed — no change |
