# Progress: Texas Government, Mapped

Claude Code updates this file at the end of every work session. Newest session first.
The plan is in `docs/BUILD_MANUAL.md`; the rules are in `CLAUDE.md`.

## Where we are

**Current phase:** Phase 0 (setup). All three "done when" checks have passed. Remaining: Katherine
looks at the preview after signing in, then merges `phase-0-setup` into `main` through a pull
request. After that, Phase 1.

- GitHub repository (public): https://github.com/jkcmishler/texas-government-mapped
- Work branch: `phase-0-setup` (pull request #1, waiting for Katherine to merge)
- Draft branch: `power-map-draft` (started from `phase-0-setup`): a draft interactive power map
  at `/power/` with check-1 facts only. Never merge it until its facts pass checks 2 and 3.
- Live address (behind a Cloudflare Access sign-in until launch):
  https://texas-government-mapped.jkcorleymishler.workers.dev/

## Phase checklist

- [ ] **Phase 0: Setup** (in progress)
- [ ] Phase 1: Data foundation and triple-check tools
- [ ] Phase 2: Research and data entry
- [ ] Phase 3: Pages and features
- [ ] Phase 4: Visuals
- [ ] Phase 5: Quality pass
- [ ] Phase 6: Automation and handoff
- [ ] Phase 7: Launch
- [ ] Phase 8: Session additions

### Phase 0 definition of done (BUILD_MANUAL.md §10)

| Item | Status | How it was checked |
|---|---|---|
| Install Astro, TypeScript, zod, Pagefind, D3, Playwright | Done, Dec. 18, 2026 | `npm run build` and `npm run test` both succeed |
| Folder structure from §4 | Done, Dec. 18, 2026 | Folders created; empty ones hold a `.gitkeep` file so git keeps them |
| `npm run dev` shows a placeholder home page | Done, Dec. 18, 2026 | Opened http://localhost:4321/ and saw the placeholder page |
| `docs/PROGRESS.md` exists | Done, Dec. 18, 2026 | This file |
| GitHub repository created | Done, Dec. 18, 2026 | Public repo `jkcmishler/texas-government-mapped`; `main` and `phase-0-setup` pushed |
| Cloudflare Workers connected; a branch push creates a Preview link | Done, Dec. 18, 2026 (Katherine to confirm by eye) | Push of `phase-0-setup` commit 5d211f6 gave a successful Workers Builds check on GitHub, built as Preview `phase-0-setup`. Preview link: https://phase-0-setup-texas-government-mapped.jkcorleymishler.workers.dev/ . Without sign-in it redirects to the Cloudflare Access login, as intended. (From outside, a made-up preview name also redirects to the login, so seeing the page needs Katherine to sign in) |
| `main` is protected | Done, Dec. 18, 2026 | GitHub ruleset "Protect main (publishing gate)" (id 29944844). GitHub's rules check for `main` lists: no deletion, no force-overwrite, changes only through a pull request; the work branch has no rules |

## Versions installed (checked against npm on Dec. 18, 2026)

| Tool | Version | Note |
|---|---|---|
| Node.js | 24.13.0 (already on this Mac) | Node 24 is a supported long-term-support release; Node 26 is the newest one. No upgrade needed now |
| Astro | 7.5.2 | |
| TypeScript | 6.0.3 | TypeScript 7.1 exists, but Astro's type checker (`@astrojs/check` 0.9.12) supports only TypeScript 5 or 6 |
| zod | 4.6.7 | |
| Pagefind | 1.6.0 | Runs at the end of `npm run build` |
| D3 | 7.9.2 | |
| Playwright | 1.66.1, with `@axe-core/playwright` 4.14.1 | Chromium test browser installed |
| Wrangler (Cloudflare's tool) | 4.176.0 | Branch Previews need 4.135.0 or later |

## Known issues

- `npm audit` reports 4 "moderate" warnings in `css-what`, a package Astro uses at build time
  to tidy SVG images. The only offered fix downgrades Astro to version 5, which is not
  acceptable. The risk is low (it only touches our own SVG files during the build, never
  visitor input). Recheck when Astro updates.

## Session log

### Dec. 18, 2026: batch 3 on the draft power map (`power-map-draft`)

Added 8 more parts of government, each from its governing law (7 new sources, 29 in all, all
saved locally and on the Wayback Machine, all backups checked):
Department of State Health Services (Health & Safety Code ch. 1001), Department of Family and
Protective Services (Human Resources Code ch. 40), Water Development Board (Water Code ch. 6),
Parks and Wildlife Department (Parks & Wildlife Code ch. 11), the independent organization for
the ERCOT power region and the ERCOT board selection committee (Utilities Code ch. 39), Texas
Legislative Council (Gov't Code ch. 323) and Office of Court Administration (Gov't Code ch. 72).

- Totals: 36 entities, 82 relationships, 11 powers, all `needs_verification`.
- DSHS and DFPS are both set to be abolished Sept. 1, 2027 unless continued (with HHSC and TWC).
- DFPS head: Human Resources Code 40.027 says the governor appoints, with Senate consent. Gov't
  Code 524.0051 says HHSC's executive commissioner appoints the head of each "health and human
  services agency"; Gov't Code 521.0001(5) lists DSHS, not DFPS, as one. Entered as governor
  appointment, with the reasoning in the row's notes for check 2.
- ERCOT: the statute never names the organization; it is "the independent organization
  certified for the ERCOT power region." Entered as entity_type `other` with that name. Its
  legal name and nonprofit status need a second source. Board: 8 members selected by the
  selection committee (one member each from the governor, lieutenant governor and speaker), plus
  ex officio members (2 PUC commissioners and the CEO, nonvoting; the "counsellor", voting).
  The PUC oversees it and may approve, disapprove or modify its budget.
- OCA: who appoints its administrative director was not found in ch. 72 as fetched; not entered.
- New relationship type on the map: `oversees` (PUC over ERCOT, Supreme Court over OCA), shown
  in an "Overseen by" card section. Statute verbs are kept: "selected by" where the law says
  select.

### Dec. 18, 2026: state agencies added to the draft power map (`power-map-draft`)

Katherine asked to add state agencies. Added 11, all from their governing statutes, fetched
this session and saved in `sources-archive/` (12 new sources, 22 in all):
Health and Human Services Commission (Gov't Code ch. 523; the old ch. 531 was recodified
there, effective April 1, 2025), Texas Education Agency (Educ. Code ch. 7), TxDOT (Transp. Code
ch. 201), TCEQ (Water Code ch. 5), DPS (Gov't Code ch. 411), TDCJ (Gov't Code chs. 492-493),
PUC (Util. Code chs. 12 and 32), Texas Workforce Commission (Labor Code ch. 301), Higher
Education Coordinating Board (Educ. Code ch. 61), Texas Ethics Commission (Tex. Const. art. 3,
sec. 24a; Gov't Code ch. 571) and the Sunset Advisory Commission (Gov't Code ch. 325).

- For each: what it is or does, who appoints its leaders (with Senate confirmation and terms
  where the statute says so), the chair if the governor designates one, and its Sunset date.
  Sunset dates are `reviews_sunset` rows from the Sunset Advisory Commission; the map shows a
  "Sunset 2027" style tag. HHSC and TWC are set to be abolished Sept. 1, 2027 unless the
  Legislature continues them. TEC is reviewed but not abolished under the Sunset Act.
- Totals now: 28 entities, 58 relationships, 10 powers, all `needs_verification`.
- The entry script is now `scripts/entry/enter_facts.py` (batch 1 plus batch 2). It also flags
  any section that appears in more than one version in a source; none did.
- Things to settle in check 2: Labor Code 301.002 does not mention Senate confirmation for
  TWC members, so none is stated; Ethics Commission rows shorten the list rule (each list
  comes from that chamber's members of each party required to hold a primary), noted on each
  row; TEC's branch is set to legislative because the Constitution creates it in Article 3.
- Map: agencies sit in a "Selected state agencies" grid under the three branches. Cards now
  have a "Sunset review" section, scroll when long, and always open beside the box instead of
  over it (a test checks this). Lines skip their labels when a box has more than 5 lines.
- Not yet: ERCOT (needs careful wording about its legal status), Department of State Health
  Services, Department of Family and Protective Services, Texas Water Development Board,
  Parks and Wildlife, Texas Legislative Council, Office of Court Administration, State Auditor.

### Dec. 18, 2026: draft power map ("Who runs Texas"), branch `power-map-draft`

Katherine asked for a visual map of Texas government with descriptions that appear when you
point at each part. This is ahead of the phase order (it is Phase 2 data plus Phase 4 visuals),
so it lives on its own branch and is labeled a draft everywhere.

- **Sources (all primary, fetched this session):** Texas Constitution Articles 3, 4, 5, 7 and 16;
  Government Code ch. 322; Agriculture Code ch. 11; Natural Resources Code ch. 31 and 81;
  Education Code ch. 7. Text comes from `tcss.legis.texas.gov/resources/<CODE>/htm/...`,
  the files behind statutes.capitol.texas.gov (the site itself is a script-built page). Local
  copies are in `sources-archive/`, with SHA-256 fingerprints and Wayback archive links in
  `data/sources.csv`. All 10 archive links return 200 (Natural Resources ch. 31 gave a 503 at
  first and worked on recheck).
- **Facts entered (check 1 only, `status = needs_verification`):** `data/entities.csv` (17),
  `data/relationships.csv` (26), `data/powers.csv` (8). Every row has a deep link to the
  exact section and a word-for-word evidence excerpt. An excerpt may join pieces from the same
  section with " … "; each piece must appear word-for-word in the saved source, and the total
  stays at 30 words or fewer. The entry script that writes these files and checks every
  excerpt against the saved source is `scripts/entry/batch1_constitution_and_statutes.py`
  (run: `python3 scripts/entry/totext.py sources-archive <tmpdir>` then
  `python3 scripts/entry/batch1_constitution_and_statutes.py . <tmpdir>`). It is a stopgap
  until the Phase 1 tools exist.
- **Publishing guard:** `src/lib/data.ts` drops every `needs_verification` row unless
  `SHOW_DRAFT_FACTS=1` (used by `npm run dev` and `npm run build:draft`) or the build is a
  Cloudflare Preview of a branch other than `main` (`WORKERS_CI_BRANCH`). Checked: a normal
  `npm run build` produces a `/power/` page with no facts and the message "No facts on this map
  have passed all three checks yet."
- **The map:** `src/components/PowerMap.astro` (layout and interaction), `src/lib/powermap.ts`
  (turns data rows into sentences; no facts are typed in code), `src/pages/power/index.astro`
  (page, draft banner, text version, "Sources for this page"). Point at, tab to or tap a box to
  see a card; click or Enter keeps it open; Escape closes it. Lines show who appoints, confirms,
  presides or co-chairs. Branch colors: executive green, legislative amber, judicial purple
  (palette checked with the dataviz validator; no red or blue).
- **Tests:** `tests/power-map.spec.ts` (accessibility scan, hover and keyboard cards, draft
  banner). Draft build: 10 of 10 pass. Normal build: 8 pass, 2 skip because the map is empty.
- **Not covered yet (needed before any of this can publish):** a second independent source for
  every high-stakes row (`source_id_2`); checks 2 and 3; a source for the State Board of
  Education's member term length; powers that come from the House and Senate rules (wait for
  the 2027 rules); agencies beyond these 17 parts of government.

### Dec. 18, 2026: Phase 0, local setup
**Done:**
- Read `CLAUDE.md` and `docs/BUILD_MANUAL.md` in full.
- Created `package.json`, `astro.config.mjs`, `tsconfig.json`, `site.config.json`,
  `.gitignore`, `.env.example`, `playwright.config.ts`.
- Built a placeholder home page (`src/pages/index.astro`, layout in `src/layouts/Base.astro`).
  It reads the site name from `site.config.json` and contains no facts.
- Added two browser tests (`tests/home.spec.ts`): the page loads, and it has no detectable
  accessibility problems (WCAG 2.2 AA rules), on desktop and phone sizes. All 4 pass.
- Kept iCloud from syncing generated folders (details in the `CLAUDE.md` iCloud section,
  updated this session because the `.nosync` symlink plan does not work with npm 11).
- Started a local git repository on the branch `phase-0-setup`.

**Not yet available (built in Phase 1):** `npm run validate` and `npm run lint:copy`.

**Decisions made:**
- `npm run build` runs `astro check` (type checking), then `astro build`, then Pagefind.
- Tests run against the built site (`astro preview`), on port 4322, so they never collide
  with `npm run dev` on 4321.

**Findings that affect the plan:**
- GitHub's branch protection is free only for **public** repositories (checked GitHub docs,
  Dec. 18, 2026). A private repository needs GitHub Pro.
- GitHub never lets someone approve their own pull request. Claude Code pushes using
  Katherine's GitHub login, so pull requests are hers, and a "1 approval required" rule would
  block her. See the recommended setup in "Waiting on Katherine."
- Cloudflare's docs now say new static sites should "start with Cloudflare Workers"; Cloudflare
  Pages is still supported on all plans and still makes a preview link for every branch.

### Dec. 18, 2026: hosting switched to Cloudflare Workers
- Katherine chose **Cloudflare Workers** instead of Cloudflare Pages.
- Added `wrangler.jsonc` (static files only, from `./dist`, no server code), installed
  Wrangler 4.176.0, and confirmed with a dry run that it packages the built site.
- Updated `CLAUDE.md` and `docs/BUILD_MANUAL.md` (tech stack and Phase 0) to say Workers.
- Settings to use when connecting in the Cloudflare dashboard (Workers Builds):
  production branch `main`; build command `npm run build`; deploy command
  `npx wrangler deploy`; preview builds turned on, with Preview command
  `npx wrangler preview`. Preview links on `workers.dev` carry a "noindex" header, so search
  engines skip them.

**Next:** Katherine's decisions below, then create the GitHub repository, connect Cloudflare,
and protect `main`.

### Dec. 18, 2026: GitHub repository and branch protection
Katherine approved: a public repository, the GitHub "noreply" commit email, and putting the
placeholder page live once Cloudflare is connected.
- Before publishing, removed the name of Katherine's employer from `CLAUDE.md` (reworded
  to "separate day job" with the same instructions) and folded local history into a single
  commit so the old wording was never pushed. Added a rule to `CLAUDE.md`: no personal
  details in committed files. Checked: no commit in the history mentions the employer;
  the only author address is the noreply one.
- Created https://github.com/jkcmishler/texas-government-mapped (public) and pushed `main`
  and `phase-0-setup`.
- Turned on a ruleset for `main`: no deletion, no force-overwrite, and changes only through
  a pull request. Required approvals are set to 0 because GitHub never lets people approve
  their own pull requests, and pull requests made by Claude Code count as Katherine's.
  The gate is that Katherine herself clicks **Merge**; Claude Code still never merges
  without her OK. No one bypasses the rules, including the repository owner.
- Not yet added: a required "checks must pass" rule. Add it once there are automated
  checks on GitHub (Cloudflare build check now; `deploy.yml` in Phase 6).
- `docs/BUILD_MANUAL.md` §7.5 ("Leads to verify") is now publicly readable in the
  repository. It is clearly labeled as unverified leads, not facts.

### Dec. 18, 2026: cleanup
- With Katherine's OK, deleted the spare package copy in `node_modules.nosync/`. The build
  still succeeds.
- Added `.node-version` (24) so Cloudflare's build uses the same Node.js major version as
  this Mac. (Cloudflare's build image preinstalls Node 22.23.4 and 24.22.1; Astro 7 needs
  22.23.4 or later.)

### Dec. 18, 2026: previews behind a sign-in
- Katherine wants Preview links to require a sign-in. Plan (from Cloudflare's "Cloudflare
  Access" docs for Workers, checked Dec. 18, 2026): set up Cloudflare Zero Trust on the
  free plan (Cloudflare asks for payment details even on the free plan, but does not charge),
  then Worker > **Access** tab > **Protect this Worker behind Access** > policy
  **Cloudflare account** (only members of Katherine's Cloudflare account can sign in).
- Katherine then decided to lock the **live site too** until launch: choose **All traffic**
  (live site and Previews), not "Previews only". At launch, switch it to **Previews only**.
  This step is in the launch checklist in `docs/BUILD_MANUAL.md` §12.
- Later effect to remember: automated tests that open Preview links (Phase 5–6) will need a
  Cloudflare Access service token stored as a GitHub Secret. Advisory readers who need to see
  a preview must be added to the Access policy by email.

### Dec. 18, 2026: Cloudflare connected
- Katherine created the Cloudflare account, connected the GitHub repository with Workers
  Builds, and turned on Cloudflare Access (Zero Trust free plan) for **All traffic** with the
  **Cloudflare account** policy.
- First build had no build command ("None"); Katherine set it to `npm run build`, and the
  retried build of `main` succeeded.
- Live address: https://texas-government-mapped.jkcorleymishler.workers.dev/ . Checked with
  `curl`: a visitor who is not signed in is redirected (HTTP 302) to the Access login page and
  receives none of the site's content.
- First Preview build failed: `npx wrangler preview` requires a `previews` block in
  `wrangler.jsonc` (it may be empty). Added `"previews": {}`; the next Preview build passed.
- Not yet on `main`: `workers_dev`, `preview_urls`, `previews` and `.node-version`. They take
  effect on the live site once `phase-0-setup` is merged.

## Waiting on Katherine

1. Open the Preview link, sign in, and confirm it shows the placeholder page:
   https://phase-0-setup-texas-government-mapped.jkcorleymishler.workers.dev/
2. Merge `phase-0-setup` into `main` through pull request #1
   (https://github.com/jkcmishler/texas-government-mapped/pull/1).
3. Look at the draft power map on its preview link (sign in first):
   https://power-map-draft-texas-government-mapped.jkcorleymishler.workers.dev/power/
   Say what to change in layout, wording or coverage. Do **not** merge `power-map-draft`.
