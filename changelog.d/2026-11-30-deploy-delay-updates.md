### Changed

- **cPanel deploys swap the site in at the end** (`scripts/cpanel-deploy.sh`, 2026-11-30, Opus, at Dermot's *"Yes, add it"*). The rsync now adds `--delay-updates`, so changed files are put in place together after the copy instead of one by one. This narrows the window in which an edition serves a mix of the old and new build. Prompted by a single server error Search Console reported on fellowshipoflight.org on 27 November.
