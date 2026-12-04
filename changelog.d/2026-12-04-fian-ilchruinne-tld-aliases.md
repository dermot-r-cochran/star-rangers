### Fixed

- **Four parked domains now 301 to fianilchruinne.com** (`lib/editions.js` ALIASES, `test/editions.test.js`, 2026-12-04, Opus). fian-ilchruinne.net, .online, .site and .space were parked on the cPanel account but missing from the registry, so the deploy wrote no redirect for them and each served a full copy of the site under its own name. Each now gets the same host-conditional 301 as the other five fianilchruinne aliases, from the next overnight deploy. Found by the 4 December security review of the cPanel domains and approved by Dermot ("Yes, all three").
