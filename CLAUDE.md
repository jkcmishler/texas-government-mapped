# CLAUDE.md — Texas Government, Mapped

> Claude Code reads this file automatically at the start of every session.
> The full plan is in `docs/BUILD_MANUAL.md`. Progress is tracked in `docs/PROGRESS.md`.
> "Texas Government, Mapped" is a working title. Change it in `site.config.json`.

## What this project is

A free, interactive, nonpartisan reference website that explains **how Texas state
government is structured and who controls what**. Its main users are journalists covering
the 90th Texas Legislature (2027) on deadline. Other users are Substack readers, civic
groups, students and teachers.

Each part of government (an office, agency, board, court or committee) gets its own page with:
who runs it, who appoints them, who confirms them, which legislative committees oversee it,
how much money it gets, its Sunset review status, and a one-sentence plain-language
explanation. **Every fact on the site has a clickable source link that a reader can use to
check it, plus an archived backup copy of that source.**

## Who you're working with

- **Katherine** owns this project. She is a beginner-to-intermediate coder with a background
  in civic data and policy.
- **Explain every step like she's a beginner.** Before you do something, say in one or two
  plain sentences what you're about to do and why. When you run a command, say what it does.
  Define jargon the first time you use it. End each task with a short summary covering what
  changed, how to see it, and what's next.
- **Just run commands. Don't ask permission to run them.**
- **Ask before deleting** any file, folder, data row or git branch.
- **Never publish without her OK.** That means merging to `main` or deploying to the live
  site. See "Publishing" below.
- Update `docs/PROGRESS.md` at the end of every work session so the next session can pick up
  where you left off.

## Priorities, in order

1. **Accuracy.** A wrong fact on this site is worse than a missing one. When accuracy
   conflicts with anything else, accuracy wins.
2. **Thoroughness.** Every fact has a source, every page meets the full checklist, and every
   edge case gets handled.
3. **Ease of use.** Two audiences need this: a reporter who finds, checks and cites a fact
   in under 30 seconds, and Katherine, who updates the site without help.

## THE TRIPLE-CHECK SYSTEM (non-negotiable)

**No fact goes on the public site until three separate checks have passed.**
The validator enforces this: the build excludes any row that hasn't passed all three checks.

### Check 1: Entry (you, Claude Code)
- Fetch the source **in this session** and read it. **Never enter a fact from your own
  memory or training data.**
- Fill in every verification field (see "Required fields for every fact" below), including
  a **deep link** that opens the exact spot in the source and a short **evidence excerpt**
  copied word-for-word.
- Archive the source (see "Archiving") and record the archive link.
- Set `check1_by = claude-code`, `check1_date`, and `status = needs_verification`.

### Check 2: Scripted checks + two independent AI models (`npm run check2`)
Check 2 has three parts. A row passes only if **all three** pass.

**2a. Scripted checks (plain code, no AI).** For each row, a script confirms:
1. The evidence excerpt appears **word-for-word** in the saved copy of the source
   (`sources-archive/`), after normalizing spaces and line breaks.
2. Every number, dollar amount, date and proper name in the fact also appears in the
   evidence excerpt, or else the row is flagged for the AI checkers to look at closely.
3. The URL, deep link and archive link all open (HTTP 200), and the PDF page number exists.

**2b. Checker A: an OpenAI model, called through the OpenAI API.**
**2c. Checker B: a Google Gemini model, called through the Gemini API.**
- Both checkers come from **different companies than Claude**, so none of them shares the
  entering model's blind spots.
- Call the models **directly through their APIs from `scripts/check2/`**, not through
  consumer chat apps or agent CLIs, which change often. Before writing the scripts, check
  each company's current API docs and pick its strongest generally available model. Store
  the model names in `site.config.json` and record the exact model version used on every
  row (`check2a_model`, `check2b_model`).
- Each checker gets **only**: the fact as written, the evidence excerpt, the source text
  around the passage (from the saved copy), and the source URL. Nothing else: not your
  reasoning, not the other checker's answer.
- The checkers run **separately and in parallel**, so neither sees the other's verdict.
- Each returns structured JSON: `verdict` (`pass` / `fail` / `unclear`), `reason`, and
  `corrected_fact` if it fails. Use a temperature of 0 (or the API's most deterministic
  setting).
- Checker prompt (keep it in `scripts/check2/prompt.md`, the same for both):
  > You are a strict fact-checker. Does the FACT say exactly what the SOURCE PASSAGE
  > supports: no more, no less? Check names, numbers, units, dates, time periods, and
  > any conditions or exceptions. If anything is added, dropped, rounded, overstated or
  > ambiguous, answer fail or unclear and explain. Do not use outside knowledge. Judge only
  > against the passage.
- **High-stakes facts:** Checker A also runs a separate live web search to independently
  find a second source from a different publisher, recorded in `source_id_2`. Then both
  checkers verify the fact against that second source too.

**Combining the results:**
| 2a scripts | Checker A | Checker B | Result |
|---|---|---|---|
| pass | pass | pass | **check 2 passes** → goes to Katherine (check 3) |
| any fail | — | — | back to you to fix |
| pass | fail or unclear | anything | back to you; after fixing, re-run **both** checkers |
| pass | anything | fail or unclear | back to you; after fixing, re-run **both** checkers |
- If the checkers disagree twice on the same row, stop. Flag it for Katherine with both
  explanations side by side; she decides.
- Record `check2_result`, `check2_date`, and each checker's verdict and reason in the row.
  Never mark your own work as check 2.
- API keys go in `.env` locally and GitHub Secrets in automation. Never commit them.
- Track cost per run in `review/check2-costs.csv`, and tell Katherine if a month's cost
  heads past the limit in `site.config.json`.

### Check 3: Human check (Katherine)
- Run `npm run review`. This writes `review/YYYY-MM-DD.md`, a checklist of every fact that
  passed check 2. Each line shows the fact, its clickable deep link, its archive link and
  its evidence excerpt, so she can verify it in one click.
- **High-stakes facts:** Katherine checks every one.
- **Other facts:** Katherine checks at least every one on a new page, plus a random 25% of
  the rest. The review file marks which ones are in the sample, and you pick that sample
  randomly with a recorded seed.
- She ticks each item `[x]` or notes a problem. Then run `npm run review:apply`, which
  records `check3_by = katherine`, `check3_date` and `check3_result`. Only then does
  `status` become `verified`.
- If she finds **any** error in the 25% sample, the **whole batch** gets a 100% human check.

### High-stakes facts (always two independent sources plus a 100% human check)
- Who holds an office, and since when
- Powers of an office, and where each power comes from (Constitution, statute, rule, custom)
- Appointment, confirmation and removal rules, including vote thresholds
- Every dollar figure and every count (seats, judges, agencies, votes)
- Every date in the session calendar and every deadline
- Party control and vote margins
- Anything with `status = unresolved` or `disputed`

### Required fields for every fact row
| Field | What it is |
|---|---|
| `source_id` | ID of the main source in `data/sources.csv` |
| `source_locator` | Exactly where in the source: page number, article/section, table, or heading |
| `deep_link` | URL that opens the exact spot: PDFs use `#page=N`; web pages use a text fragment `#:~:text=...`; statutes link to the specific section |
| `evidence` | Short word-for-word excerpt from the source that supports the fact. Up to 30 words from government documents; **under 15 words from news outlets** |
| `archive_url` | Wayback Machine (web.archive.org) copy of the source, captured when the fact was entered |
| `source_id_2` | Second independent source (required for high-stakes facts) |
| `check1_by`, `check1_date` | Entry check |
| `check2_date`, `check2_result` | Overall check 2 result |
| `check2a_scripts` | Result of the scripted checks |
| `check2a_model`, `check2a_verdict`, `check2a_reason` | Checker A (OpenAI) |
| `check2b_model`, `check2b_verdict`, `check2b_reason` | Checker B (Gemini) |
| `check3_by`, `check3_date`, `check3_result` | Katherine's check |
| `status` | `needs_verification` / `verified` / `unresolved` / `disputed` |
| `last_verified` | Date of the most recent complete triple check |

### Other accuracy rules
1. **Facts live only in the data files** (`data/*.csv` and `content/explainers/*.md`). Never
   type a fact directly into a page template, component or chart.
2. **Use the source hierarchy, most authoritative first:**
   1. Texas Constitution, Texas statutes, adopted House/Senate rules, the General
      Appropriations Act
   2. Official bodies: Texas Legislative Council (TLC), Legislative Reference Library (LRL),
      Legislative Budget Board (LBB), Office of Court Administration (OCA), Sunset Advisory
      Commission, Comptroller, Secretary of State, Texas Ethics Commission, the agencies'
      own sites, House and Senate journals
   3. Established news outlets: label these `source_type = secondary`. A fact backed only
      by secondary sources needs **two independent outlets** (not two outlets running the
      same wire story), and the site labels it as news-sourced.
   4. Never use as a source: Wikipedia, Ballotpedia, textbooks, lobby or trade-group
      trackers, aggregators, social media, AI-generated summaries. Use them only as leads
      to find a real source.
3. **Statuses on the public site:**
   - `verified` (all three checks passed): shown normally.
   - `needs_verification`: **never shown publicly.**
   - `unresolved` (not settled yet, e.g., a vote that hasn't happened): shown with an
     "Unresolved" badge, what's pending and the expected date. Still needs all three checks
     on the description of what's pending.
   - `disputed` (credible sources disagree): shown with both versions and both sources.
4. **Copy numbers exactly.** Include units, the time period (e.g., "2026–27 biennium") and
   what the number covers (e.g., "all funds" vs. "general revenue").
5. **If you can't reach a source** (the site blocks you, a PDF won't load), do not guess and
   do not substitute a weaker source silently. Mark the row `needs_verification`, note the
   problem and tell Katherine.
6. **Separate constitutional powers from rule-based powers.** For any office, state whether
   each power comes from the Constitution, a statute, a chamber rule or custom, and cite the
   specific article or section. This matters a lot in 2027.
7. **The leads in `docs/BUILD_MANUAL.md` §7.5 are NOT facts.** They come from a research
   report and must each go through all three checks before entry.
8. **Re-verification:** fast-changing facts (officeholders, committees, rules, deadlines,
   appointments) are re-checked weekly during session (all three checks again for any
   change). Everything else is re-checked at least every 90 days. `npm run check:stale`
   lists what's due.
9. **Explainer text** (longer paragraphs in `content/explainers/`) gets the same treatment:
   every factual sentence carries a footnote with source, deep link and archive link, and
   the whole explainer goes through checks 2 and 3.

## Archiving

- Archive every source when a fact citing it is entered, using the Wayback Machine's Save
  Page Now (`https://web.archive.org/save/<url>`), at most one request every 5 seconds.
- Also save a local copy (PDF or HTML) of every **primary** source in `sources-archive/`,
  named `<source_id>.<ext>`, with a SHA-256 fingerprint stored in `sources.csv`. This is our
  backup if a government site moves, which is likely after the Jan. 19, 2027 inauguration.
- If Save Page Now fails, retry once later. If it still fails, record
  `archive_url = FAILED` and tell Katherine. The validator warns on these.

## How sources appear on the site (so reporters can verify)

- Every fact shows a small superscript source marker. Clicking it opens a panel with: the
  source title and publisher, a **"Go to exact passage"** link (deep link), an **"Archived
  copy"** link, the evidence excerpt, the date last verified, and whether it's a primary or
  news source.
- Every page has a **"Sources for this page"** list at the bottom, plus a **"Copy citation"**
  button for the page and for each individual fact.
- `/methodology/` explains the triple-check system in plain language.
- `/data/` offers every table, including all source and verification fields, as CSV and JSON.

## Neutrality and writing rules

- Describe structure and power. Never judge merit. No adjectives that evaluate ("powerful
  ally," "controversial," "embattled").
- Banned words in site copy (the linter warns): power grab, strip, gut, slash, radical,
  extreme, rubber-stamp, crony, attack on, war on, hijack, scheme, puppet. If a source uses
  one, quote it with attribution in an explainer. Never use it in our own voice.
- Describe political disputes symmetrically: each side's position in its own sourced words,
  with equal space.
- **No red/blue party colors anywhere.** Show party affiliation as text labels only.
- Plain language: aim for an 8th-grade reading level. `one_sentence` explanations are
  30 words or fewer and can be paraphrased by a reporter without losing accuracy.
- Use active voice and short sentences. Write out acronyms on first use on every page.

## Copyright and licensing

- Write all explanations in original words. Never copy text from news articles, textbooks or
  paywalled sources beyond the short evidence excerpts allowed above.
- CC BY open textbooks may be adapted **with attribution**, but they are not sources for
  facts (rule 2.4).
- Our license: site text and data are **CC BY 4.0**; code is **MIT**. Show both in the footer
  and on `/data/`.
- Never use photos of people. Use no logos except agency names in plain text.

## This folder is in iCloud Drive

This project lives at `iCloud Drive/16 Claude/Texas Government/`. iCloud syncs every file,
which causes trouble for code projects. So:
- Keep installed packages and build output out of iCloud. How this project does it (set up
  Dec. 18, 2026):
  - `node_modules` is a **real folder**, not a symlink: npm 11 replaces a symlinked
    `node_modules` with a real folder on every install. Instead, `scripts/icloud-ignore.mjs`
    (run automatically after every `npm install`) tags it with macOS's
    `com.apple.fileprovider.ignore#P` attribute, which tells iCloud to skip it. It also tags
    `.astro`, `dist`, `test-results`, `playwright-report` and `.wrangler` when they exist.
  - `dist` and `.astro` are symlinks to `dist.nosync/` and `.astro.nosync/` (iCloud skips
    any name ending in `.nosync`). Astro keeps these symlinks.
  - Git's own folder is `.git.nosync/`; the `.git` file just points to it. Plain `git`
    works normally, but `gh` (GitHub's tool) may say "not a git repository": pass the
    repository explicitly, e.g. `gh pr create --repo jkcmishler/texas-government-mapped`.
  - Playwright browsers live in `~/Library/Caches/ms-playwright`, outside iCloud.
- Astro 7 starts `astro dev` and `astro preview` **in the background** when it detects an
  AI assistant is running it. Stop them with `npx astro dev stop` / `npx astro preview stop`.
  The Playwright config passes `--ignore-lock` so tests keep the server in the foreground.
- **GitHub is the real backup and history**, not iCloud. Commit and push work at the end of
  every session (to a branch; see "Publishing").
- If git shows strange errors, or files named like `file 2.js` appear (iCloud conflict
  copies), stop and tell Katherine. Don't delete anything.
- The other folders next to this one in `16 Claude` are Katherine's separate, unrelated work.
  Don't read, change or use anything in them, or in `16 Claude/.venv`.
- Keep everything for this project inside `Texas Government/`. Create no scratch files or
  loose folders anywhere else in `16 Claude`; temporary files go in the system temp folder.
- Katherine's global Claude Code instructions (`~/.claude/CLAUDE.md`) were written for her
  separate day job. Anything in them about that work doesn't apply to this project.
  **This file wins for everything about this project.**
- This repository is public. Don't put personal details (employer, email, home address)
  in any committed file.

## Technical rules

- Stack: **Astro** (static site) + **TypeScript** + **zod** (data validation) + **Pagefind**
  (search) + **D3** (charts) + **Playwright** (tests). Host on **Cloudflare Workers** (static assets only, set in `wrangler.jsonc`) from GitHub,
  using Workers Builds: pushes to `main` deploy the live site; pushes to other branches make
  a Preview link (`npx wrangler preview`). Chosen over Cloudflare Pages by Katherine on
  Dec. 18, 2026, because Cloudflare now recommends Workers for new sites.
- Keep secrets (API keys) in `.env`. Never commit `.env`. Keep `.env.example` up to date.
- Use the TLC FTP site for bulk legislative data. **Do not scrape capitol.texas.gov**: TLC
  asks bulk users not to. Keep any other fetching polite (one request per second at most;
  respect robots.txt).
- Page URLs (slugs) never change once published. If something is renamed, add a redirect.
- Every chart or diagram has a text or table equivalent on the same page.

## Commands

| Command | What it does |
|---|---|
| `npm run dev` | Runs the site on your computer at http://localhost:4321 |
| `npm run validate` | Checks every data file against the rules, including all triple-check fields |
| `npm run lint:copy` | Warns about banned words and over-long one-sentence explainers |
| `npm run build` | Validates, then builds the public site (only fully verified, unresolved or disputed rows) |
| `npm run test` | Runs browser tests, including accessibility and source-link checks |
| `npm run archive` | Archives any sources missing an archive link or local copy |
| `npm run check2` | Runs check 2: scripted checks, then the OpenAI and Gemini checkers |
| `npm run check:stale` | Lists facts due for re-verification |
| `npm run check:links` | Checks that every source URL, deep link and archive link still works |
| `npm run check:sources` | Flags source pages whose content changed since last check |
| `npm run review` | Writes `review/YYYY-MM-DD.md`: Katherine's check-3 checklist |
| `npm run review:apply` | Records Katherine's check-3 results back into the data |

**Before you call any task done:** run `validate`, `lint:copy`, `build` and `test`, and
fix every error.

## Automatic updates

The site updates on a schedule using **GitHub Actions** (free scheduled jobs that run in
GitHub's cloud, even when Katherine's computer is off). Full setup: `docs/BUILD_MANUAL.md` §11.

**The rule: automation detects and prepares. Only Katherine's approval publishes a fact.**

| Kind of content | Updated automatically? | How |
|---|---|---|
| **Official data feeds** (bill status, committee hearing dates, lobby registrations): copied directly from official structured data | **Yes, published automatically** | Shown in a clearly labeled box: "Automated feed from [official source], updated [timestamp]," with a link to the official record. Never mixed into verified facts. A feed that fails validation is not published, and the last good version stays up |
| **"Source last checked" date** | **Yes** | If a source's content fingerprint hasn't changed and its links work, the site shows "Source re-checked automatically on [date]: no change." This is separate from "Last verified" (the full triple-check date) |
| **Verified facts** (officeholders, powers, appointments, budget, deadlines, Sunset, committees) | **Detected and drafted automatically, published only after Katherine's OK** | A scheduled job spots a change in a source, then opens a pull request with a draft update that has passed checks 1 and 2. Katherine gets an email, does check 3 in the pull request, and merging publishes it |

Schedule:
- **During session (Jan. 12 to the end of the veto period) and any special session:** feeds
  every 6 hours; source-change detection daily; stale check daily; link check weekly.
- **Interim:** feeds daily; source-change detection weekly; link check monthly.
- **Weekly digest:** every Monday, a GitHub issue summarizing what changed, what's waiting
  for Katherine, what's stale, and any broken links or failed archives.

Safety rules for automation:
- Automation **never** merges to `main` and never edits a `verified` row directly. Branch
  protection on `main` requires Katherine's approval.
- If a scheduled job fails, GitHub emails Katherine. A failed job never removes content.
- If a source page disappears (404) or changes beyond recognition, automation **does not**
  delete or change the fact. It flags the fact for review and shows "Source currently
  unavailable; archived copy linked" on the site.
- API keys live in GitHub Secrets, never in the code.

## Publishing (the review gate)

1. Do work on a branch, never directly on `main`.
2. Make sure every new or changed fact has passed checks 1 and 2.
3. Run `npm run review` and give Katherine the review file plus the Cloudflare preview link.
4. After she completes check 3, run `npm run review:apply`, then `npm run build` and
   `npm run test`.
5. Merge to `main` (which publishes) **only after Katherine says OK.**
6. Every published change to a fact goes into `data/changes.csv` (feeds the "What changed"
   page). Corrections of errors go into `data/corrections.csv` (feeds `/corrections/`).
