# Build Manual: Texas Government, Mapped

**For:** Claude Code (the builder) and Katherine (the owner)
**Written:** Dec. 17, 2026
**Target launch:** Jan. 9–11, 2027, before the 90th Legislature convenes (verify this date; see §7.5)
**Priorities:** 1. Accuracy  2. Thoroughness  3. Ease of use

`CLAUDE.md` holds the rules that apply every session. This manual holds the plan: what to
build, in what order, and how to know each step is done. If the two ever conflict,
**`CLAUDE.md` wins.**

---

## 0. Quick start (Katherine, read this first)

### One-time setup (about 1 hour)
1. Install these on your computer, if you don't have them already. Claude Code can walk you
   through each one.
   - **Node.js** (the LTS version) from nodejs.org
   - **Git** from git-scm.com
   - A free **GitHub** account (github.com)
   - A free **Cloudflare** account (cloudflare.com), used later for hosting
2. Make an empty folder, for example `Documents/texas-gov-map`.
3. Put `CLAUDE.md` in that folder. Make a subfolder called `docs` and put this file in it as
   `docs/BUILD_MANUAL.md`.
4. Open Claude Code in that folder and paste:

   > Read CLAUDE.md and docs/BUILD_MANUAL.md completely. Then start Phase 0. Explain each
   > step to me like I'm a beginner.

### Every work session after that
Open Claude Code in the folder and paste:

> Read CLAUDE.md, docs/BUILD_MANUAL.md and docs/PROGRESS.md. Tell me where we are, then
> continue with the next unfinished step.

### Your three jobs
1. **Check 3:** review the facts that Claude Code entered and that the scripts plus two
   independent AI models (OpenAI and Gemini) have already checked. You'll get a
   checklist file with one-click source links. See §6.
2. **Approve publishing:** nothing goes live without your OK.
3. **Make editorial calls:** wording, what to include, and how to describe contested issues.

The ready-to-paste prompt for each phase is in §10.

---

## 1. What we're building and for whom

### The problem
No single, current, interactive public map shows how Texas state government is structured
and who controls what. Official resources each cover one piece: the OCA court chart, the
LBB budget charts, the TLC bill-process guides, appointment lists, salary data. None
connects **agency → governing board → who appoints it → Senate confirmation → committee
of jurisdiction → budget → Sunset status**, and none reflects the January 2027 change in
leadership. (These findings come from a December 2026 research report. Re-confirm them
in Phase 2 by checking the Texas Politics Project, Texas 2036, the League of Women Voters
of Texas and the TSHA Handbook for anything similar.)

### Primary user: a Capitol reporter on deadline
They need to answer these questions **in under 30 seconds, with a source they can check
and cite**:
- Who controls this agency? Who appoints its board, when do terms expire, and did the Senate
  confirm them?
- Which committee in each chamber handles this, and who chairs it?
- How much money does it get?
- Is it up for Sunset review?
- What can the governor, lieutenant governor or speaker actually do, and where does each
  power come from?
- When is the next deadline?
- What does this term mean (for example, "chubbing," "point of order," "holdover")?

### Secondary users
Katherine's Substack readers, civic groups, teachers and students (Texas college students
take state government courses), legislative staff and new appointees.

### What we are NOT building (at least before launch)
- A bill tracker. Texas Legislature Online (TLO), Open States and LegiScan already do this;
  we link to them.
- Opinion or analysis. That belongs on the Substack, kept visually and editorially separate.
- Anything about candidates or elections beyond who holds which office.

---

## 2. Scope

### MVP, by Jan. 9, 2027
1. **"Who runs Texas" power map:** the top elected and appointed offices, the Legislature and
   the high courts, with each power's legal basis.
2. **About 25 entity pages** for high-profile agencies and boards (list in §7.2).
3. **Courts page:** an interactive version of the OCA court structure chart.
4. **Session calendar** with every key date and deadline.
5. **Glossary** of about 40 terms (list in §7.4).
6. **Trust pages:** Methodology (the triple-check system), Corrections, What Changed,
   About/Nonpartisan statement, Data downloads.
7. **Journalist tools:** search, permalinks, source panels, copy citation, embeds, CSV/JSON
   downloads.
8. **Automation, part 1:** archiving, link checks, stale checks, source-change detection,
   weekly digest (§11).

### During session (January–June 2027), in priority order
1. **Appointments and confirmations tracker:** nominations, Senate Nominations Committee
   action, confirmation votes, holdovers, terms expiring.
2. **Chamber rules tracker:** what changed in the 2027 House and Senate rules compared with
   2025, with each change sourced to the adopted rules.
3. **Committees and jurisdiction:** chairs, members and which agencies each committee
   oversees, once committees are named.
4. **Full agency list:** every agency in the Comptroller's agency-number list.
5. **"Bills that touch this agency" automated feed** (from the TLC FTP site or Open States).
6. **Budget tracker:** the General Appropriations Act (GAA) as it moves through the House
   version, Senate version, conference, final and vetoes.
7. **Lobby layer (neutral):** "Registered lobbyists who list this subject," from Texas Ethics
   Commission data, with no inferences.
8. **Automation, part 2:** automated feeds and change-detection pull requests (§11).

### After session
Austin and Travis County; special districts (MUDs, ISDs, river authorities); then federal
and international, reusing the same data model.

**If time runs short before launch, cut from the bottom of the MVP list, never from the
triple-check system.** A smaller site that is 100% verified beats a bigger one that isn't.

---

## 3. Tech stack, and why

| Tool | What it does | Why this one |
|---|---|---|
| **Astro** | Builds the website from templates and data | Makes fast, plain web pages with a stable URL for every entity, which is good for citing and search engines. Beginner-friendly docs |
| **TypeScript + zod** | Checks the data | zod describes what each data row must look like, and the build stops if anything is missing or malformed |
| **CSV files** | Store the data | Katherine can open and edit them in Excel or Google Sheets. Git keeps a full history of every change |
| **Pagefind** | Site search | Works without a server, is free and fast |
| **D3** | Interactive diagrams | The standard library for custom data visuals |
| **Playwright + axe** | Automated browser tests and accessibility checks | Catches broken pages, broken source links and accessibility problems before publishing |
| **GitHub** | Stores the code and data, and runs scheduled jobs (GitHub Actions) | Free; full change history; automation |
| **Cloudflare Workers** | Hosts the site | Free for static sites; gives every branch a private-ish preview link for review before publishing. (Changed from Cloudflare Pages on Dec. 18, 2026: Cloudflare now recommends Workers for new sites.) |
| **Wayback Machine** | Archives sources | Free public archive reporters already trust |

Before installing anything, Claude Code checks each tool's current documentation and
uses current stable versions.

---

## 4. Folder structure

```
texas-gov-map/
├── CLAUDE.md                  ← rules (read every session)
├── site.config.json           ← site name, URL, contact email, stale-day settings
├── docs/
│   ├── BUILD_MANUAL.md        ← this file
│   ├── PROGRESS.md            ← checklist Claude Code updates every session
│   ├── HOW_TO_UPDATE.md       ← plain-language guide for Katherine (written in Phase 6)
│   └── STYLE_GUIDE.md         ← writing and neutrality rules with examples
├── data/                      ← ALL facts live here
│   ├── sources.csv
│   ├── entities.csv
│   ├── officeholders.csv
│   ├── powers.csv
│   ├── relationships.csv
│   ├── budget.csv
│   ├── sunset.csv
│   ├── committees.csv
│   ├── deadlines.csv
│   ├── glossary.csv
│   ├── changes.csv
│   └── corrections.csv
├── content/explainers/        ← longer plain-language explainers (Markdown + footnotes)
├── feeds/                     ← automated official-data feeds (machine-written)
├── sources-archive/           ← local copies of primary sources + fingerprints
├── review/                    ← check-3 checklists for Katherine
├── scripts/                   ← validate, archive, review, check-stale, check-links, etc.
├── src/                       ← Astro site (pages, components, layouts)
├── tests/                     ← Playwright tests
└── .github/workflows/         ← scheduled automation
```

---

## 5. Data model

Separate values in multi-value fields with `;`. Write dates as `YYYY-MM-DD`. IDs are
lowercase slugs (`texas-commission-on-environmental-quality`) and **never change**.

### 5.1 Verification fields (on every fact table)
Every fact table (everything except `sources.csv`, `changes.csv` and `corrections.csv`)
includes the verification fields defined in `CLAUDE.md`:
`source_id, source_locator, deep_link, evidence, archive_url, source_id_2, check1_by,
check1_date, check2_date, check2_result, check2a_scripts, check2a_model, check2a_verdict,
check2a_reason, check2b_model, check2b_verdict, check2b_reason, check3_by, check3_date,
check3_result, status, last_verified, source_last_auto_checked, high_stakes (true/false),
notes`

Below, "+ verification fields" means these columns are included.

### 5.2 `sources.csv`
`source_id, title, publisher, url, source_type (primary/secondary), document_date,
accessed_date, archive_url, local_copy_path, sha256, content_fingerprint,
fingerprint_checked_date, license_note, notes`

### 5.3 `entities.csv`: every office, agency, board, court, chamber and committee
`entity_id, comptroller_agency_number, name, short_name, acronym, entity_type, branch,
parent_entity_id, governing_structure, one_sentence, website, explainer_path, display_order`
+ verification fields

- `entity_type`: `elected_office | appointed_office | agency | board | commission | court |
  chamber | legislative_agency | committee | other` (any `other` needs a note)
- `branch`: `executive | legislative | judicial`
- `governing_structure`: `elected_single | appointed_single | elected_board |
  appointed_board | mixed | n/a`
- Use the Comptroller's agency number as a secondary ID where one exists.

### 5.4 `officeholders.csv`
`office_id, person_name, title, party_label, selection_method (elected/appointed/
elected_by_chamber), term_start, term_end, is_holdover, is_acting, as_of_date`
+ verification fields (always `high_stakes = true`)

- During the January transition, keep both the current holder and the incoming holder,
  each with dates. The site shows "Office-holder as of [date]" and switches automatically
  on the date.
- `party_label` is shown as text only, and only for elected partisan offices.

### 5.5 `powers.csv`: what each office can do, and where the power comes from
`power_id, office_id, power_summary, legal_basis (constitution/statute/chamber_rule/
custom/court_ruling), citation, can_be_changed_by, effective_date`
+ verification fields (always `high_stakes = true`)

Example of the distinction that matters in 2027: "Presides over the Senate" (Constitution:
cite the article and section) vs. "Appoints Senate committee chairs" (Senate rules: cite
the rule number in the **adopted 2027 rules**; mark `unresolved` until the rules are adopted).

### 5.6 `relationships.csv`: who appoints, confirms or oversees whom
`relationship_id, from_id, to_id, relationship_type, conditions, term_length, count`
+ verification fields

- `relationship_type`: `appoints | confirms | elects | removes | oversees |
  has_jurisdiction_over | funds | reviews_sunset | appeals_to | presides_over | chairs |
  member_of | co_chairs`
- `conditions`: plain text such as "with advice and consent of the Senate (two-thirds of
  senators present)". Cite the exact provision.
- `count`: for boards, e.g. "9 members"

### 5.7 `budget.csv`
`entity_id, biennium, gaa_article, all_funds, general_revenue, budget_stage
(introduced_house/introduced_senate/passed_house/passed_senate/conference/enrolled/
post_veto), what_is_included`
+ verification fields (always `high_stakes = true`)

### 5.8 `sunset.csv`
`entity_id, review_cycle, legislative_session, review_status, staff_report_url,
commission_decision_url, sunset_bill, next_review`
+ verification fields

### 5.9 `committees.csv`
`committee_id, chamber, name, session, chair, vice_chair, members, jurisdiction_summary`
+ verification fields

### 5.10 `deadlines.csv`
`deadline_id, date, time, event, chamber, plain_explanation, legal_basis`
+ verification fields (always `high_stakes = true`)

### 5.11 `glossary.csv`
`term_id, term, short_definition (≤30 words), longer_explanation, related_entity_ids,
see_also`
+ verification fields

### 5.12 `changes.csv` and `corrections.csv`
- `changes.csv`: `date, table, row_id, field, old_value, new_value, reason, source_id`.
  Generated automatically from git when a change is merged. Feeds `/changes/` and an RSS
  feed.
- `corrections.csv`: `date, page, what_was_wrong, what_is_correct, how_found, source_id`.
  Feeds `/corrections/`. A correction is any published fact that was wrong, as opposed to a
  fact that changed because the world changed.

### 5.13 Validator (`npm run validate`): checks that fail the build
1. Every required column is present, and every row matches its zod schema.
2. IDs are unique, and every referenced ID (`office_id`, `source_id`, `parent_entity_id`, etc.)
   exists.
3. Every fact row has every verification field filled in for its status.
4. `verified` rows have `check1`, `check2 = pass` and `check3 = pass`, in date order.
5. `high_stakes` rows have a `source_id_2` that points to a **different publisher** than
   `source_id`.
6. Every `deep_link` is a valid URL; PDFs use `#page=`.
7. News-sourced `evidence` is under 15 words; government `evidence` is 30 words or fewer.
8. `one_sentence` and `short_definition` are 30 words or fewer.
9. Dates are valid; `term_start` comes before `term_end`; no deadline falls outside its
   session.
10. Numbers parse as numbers, and budget rows include `biennium` and `what_is_included`.
11. `archive_url` is present (a missing archive only warns if it's marked `FAILED`).

**Warnings (shown but don't fail the build):** stale rows, banned words, reading level
above grade 10, `archive_url = FAILED`, secondary-only facts.

---

## 6. The accuracy system, step by step

`CLAUDE.md` defines the rules. This section explains how to carry them out.

### 6.1 Entering a batch (check 1)
1. Pick a small batch: one entity and all its facts, or about 10–20 rows.
2. Fetch each source. Find the exact passage. Build the deep link:
   - PDF: `https://.../file.pdf#page=12`
   - Web page: `https://.../page#:~:text=exact%20phrase` (test that it highlights the
     right spot)
   - Statute: link to the specific section on statutes.capitol.texas.gov; the Constitution
     to the specific article and section
3. Copy the evidence excerpt word-for-word.
4. Run `npm run archive` to capture Wayback and local copies.
5. Write the row with `status = needs_verification`.
6. Run `npm run validate`.

### 6.2 Independent re-check (check 2)
Check 2 has three parts: scripted checks, then two AI models from two different companies,
neither of them Claude. `CLAUDE.md` defines the exact rules and how results combine.

- Run `npm run check2 -- --batch <id>`. This runs:
  1. **Scripted checks:** the evidence appears word-for-word in the saved source; every
     number, date and name in the fact appears in the evidence; all links open.
  2. **Checker A (OpenAI API)** and **Checker B (Gemini API)**, in parallel, each seeing
     only the fact, the evidence, the surrounding source text and the URL.
- Results are written back into each row. A summary prints showing passes, failures and
  disagreements.
- Fix failures, then re-run `npm run check2` on those rows. Both checkers always re-run.
- Rows where the checkers disagree twice go to Katherine with both explanations.

**Why this design:**
- The scripts catch mechanical errors (a misquoted excerpt, a typo in a number, a broken
  link) with zero judgment involved.
- Two models from different companies catch meaning errors (overstating, dropping a
  condition) with different blind spots, and neither shares the blind spots of Claude Code,
  which entered the fact.
- Calling the APIs directly from a script keeps the checkers stable and the inputs
  identical, and it stops a checker from wandering off to search other pages.

**Setup Katherine does once (Claude Code walks her through it):**
- Create an OpenAI API account and a Google AI Studio (Gemini API) account.
- Add a payment method to each, and set a **monthly spending limit** in each account's
  dashboard.
- Put the keys in `.env` locally (Claude Code creates the file) and in GitHub Secrets for
  automation.
- Before turning the checkers on, Claude Code estimates the monthly cost from the expected
  number of facts and writes it in `docs/PROGRESS.md`.

### 6.3 Human check (check 3)
`npm run review` creates `review/YYYY-MM-DD.md`, which looks like this:

```
## Texas Commission on Environmental Quality (high-stakes: 3, sampled: 2 of 6 others)

- [ ] **Governed by a 3-member commission appointed by the governor with Senate consent.**
      Evidence: "…exact words…"
      → Go to passage: <deep link>   → Archived: <archive link>   → 2nd source: <link>
```

Katherine ticks `[x]`, or writes `PROBLEM:` with a note under the item. Then run
`npm run review:apply`.

### 6.4 After publishing
- `npm run check:stale` lists rows due for re-checking (weekly during session for
  fast-changing tables, 90 days for everything else; set in `site.config.json`).
- `npm run check:sources` re-fingerprints source pages; any change flags the facts citing
  that source.
- Any published fact found to be wrong gets fixed through all three checks, logged in
  `corrections.csv` and shown on `/corrections/` with the date.

---

## 7. Content plan

### 7.1 Power map (MVP)
Cover these offices and bodies. Each gets `powers.csv` rows separating constitutional,
statutory and rule-based powers, plus `officeholders.csv` rows for the current and incoming
holders.
- Governor
- Lieutenant governor
- Speaker of the House
- Attorney general
- Comptroller of public accounts
- Commissioner of the General Land Office
- Commissioner of agriculture
- Railroad Commission (3 elected commissioners)
- State Board of Education (elected members)
- Secretary of state (appointed)
- Texas Senate and Texas House (membership, party breakdown, presiding officer)
- Legislative Budget Board (membership and how it's chosen)
- Supreme Court of Texas and Court of Criminal Appeals

Mark anything that depends on the Jan. 12 rules votes or the Jan. 19 inauguration as
`unresolved`, with the expected date. Update it the day it's settled.

### 7.2 MVP entity pages (about 25)
Confirm each name and agency number against the Comptroller's list before building the page.
- **Health and human services:** Health and Human Services Commission; Department of State
  Health Services; Department of Family and Protective Services
- **Education:** Texas Education Agency; Higher Education Coordinating Board; State Board of
  Education
- **Transportation and public safety:** Texas Department of Transportation; Department of
  Public Safety; Texas Department of Criminal Justice; Texas Juvenile Justice Department
- **Environment and natural resources:** Texas Commission on Environmental Quality; Railroad
  Commission; Texas Water Development Board; Texas Parks and Wildlife Department; General
  Land Office
- **Energy:** Public Utility Commission; ERCOT (verify and explain its legal status and its
  relationship to the PUC precisely; it is not the same kind of body as an agency)
- **Food and agriculture:** Texas Department of Agriculture; Texas State Soil and Water
  Conservation Board; Texas Animal Health Commission
- **Workforce and economy:** Texas Workforce Commission
- **Oversight and government operations:** Sunset Advisory Commission; Legislative Budget
  Board; Texas Legislative Council; Texas Ethics Commission; Office of the Attorney General;
  Comptroller of Public Accounts; Secretary of State

Each entity page includes: one-sentence explainer; governing structure; who appoints,
how many members, term length, and whether the Senate confirms; current leadership; budget
(GAA article and 2026–27 amount); Sunset status; committees of jurisdiction (filled in once
committees are named); a link to the agency's site; and "Sources for this page."

### 7.3 Courts
Rebuild the OCA "Court Structure of Texas" chart (October 2026) as an interactive diagram,
crediting OCA. Each level shows: number of courts and judges, jurisdiction in one sentence,
how judges are selected, and where appeals go. Include the Fifteenth Court of Appeals and
the Business Court, with plain-language explanations. A table version sits below the diagram.

### 7.4 Glossary seed list (verify every definition)
Each term needs a definition sourced to TLC, LRL, a chamber's rules, the Constitution or
statute.
- **Session basics:** biennium; regular session; special session; sine die; pre-filing; bill
  filing deadline; interim; interim charges
- **Bill types and stages:** bill; joint resolution; concurrent resolution; caption;
  committee referral; committee substitute; fiscal note; bill analysis; second reading;
  third reading; suspension of the constitutional three-day rule; record vote; enrolled bill
- **House and Senate procedure:** calendars committee (House); local and consent calendar;
  the Senate's threshold for bringing a bill to the floor; point of order; chubbing;
  filibuster; quorum and quorum break; tag (Senate); conference committee; parliamentarian
- **Executive powers:** veto; line-item veto; emergency item; advice and consent; senatorial
  courtesy; holdover; plural executive
- **Budget and review:** General Appropriations Act; GAA article; rider; Legislative Budget
  Board; Biennial Revenue Estimate; Sunset review; constitutional amendment election

### 7.5 Leads to verify (NOT facts; every one needs all three checks)
These come from a December 2026 research report that relied partly on secondary sources.
Use them to know what to look for, never as sources.
- **Session dates (reported):** the 90th Legislature convenes Jan. 12, 2027; bill
  pre-filing opened Nov. 9, 2026; the 60-day filing deadline is March 12, 2027; sine die is
  May 31, 2027. End-of-session deadlines were reported as May 14, May 26 and May 30.
  → Verify against the TLC legislative calendar and the Constitution.
- **Executive transition (reported):** Gina Hinojosa won the governorship and Vikki
  Goodwin won lieutenant governor in the Nov. 3, 2026 election; newly elected statewide
  officials take office Jan. 19. → Verify with the Secretary of State's canvass results
  and the official inauguration date.
- **Senate (reported):** 19 Republicans and 12 Democrats. Senate Republicans are discussing
  rule changes that would move traditional lieutenant governor powers, such as appointing
  committees and referring bills, to the Senate itself or a majority leader. The rules are
  adopted on the first day. → Verify with the SOS results and the adopted Senate rules.
- **House (reported):** a Democratic majority, with counts reported as 83–67 or 84–66.
  Rep. Senfronia Thompson is reported to be the presumptive speaker. → Verify with the
  canvass and the House Journal on Jan. 12.
- **Constitutional and statutory lieutenant governor powers (reported):** presides over the
  Senate; breaks ties; co-chairs the LBB with the speaker. → Verify the constitutional
  article and the Government Code section.
- **Confirmation (reported):** Senate confirmation traditionally requires two-thirds of
  senators present. → Verify the exact constitutional provision and Senate rule. Do not
  publish any "neither party can confirm alone" arithmetic unless it is stated in, or
  directly calculated from, verified provisions, and show the calculation.
- **Appointments (reported):** most boards have six-year staggered terms; a recent
  constitutional amendment limits how long some unpaid holdover appointees may serve.
  → Verify the amendment text, its effective date and who it covers.
- **Budget (reported):** 2026–27 all-funds appropriations of $338.2 billion and general
  revenue of $149.8 billion (LBB Fiscal Size-Up). → Verify with the LBB document and note
  exactly what's included; other sources report slightly different totals.
- **Courts (reported, from the OCA October 2026 chart):** 15 courts of appeals, including
  a statewide Fifteenth Court of Appeals; a Business Court with divisions. → Verify every
  count directly from the OCA chart.
- **Sunset 2026–27 cycle (reported):** centered on the health and human services system
  (HHSC, DSHS, DFPS) plus the Texas Workforce Commission and others. → Verify with the
  Sunset Commission's own list.
- **Agency count:** depends on what's counted. Don't publish one number without defining it.
- **The governor's and lieutenant governor's websites** will likely change after Jan. 19.
  → Archive the relevant pages (appointments lists and process pages) **before Jan. 19**.

---

## 8. Pages and features

### 8.1 Pages
| URL | Page |
|---|---|
| `/` | Home: search box, "Who runs Texas" summary, next deadline, "What changed this week," links to the main sections |
| `/power/` | Power map: interactive diagram plus a full text version |
| `/entity/<id>/` | One page per entity |
| `/courts/` | Court structure |
| `/calendar/` | Session calendar and deadlines (also downloadable as .ics for calendar apps) |
| `/glossary/` | Glossary, with `#term-id` anchors so reporters can link to a single term |
| `/appointments/` | Appointments tracker (during session) |
| `/rules/` | 2027 chamber rules changes (during session) |
| `/changes/` | What changed, newest first, with RSS feed |
| `/corrections/` | Corrections log |
| `/methodology/` | How we verify: the triple-check system, source hierarchy, statuses, re-check schedule |
| `/about/` | Who runs the site, nonpartisan statement, funding disclosure, contact |
| `/data/` | Downloads: every table as CSV and JSON, data dictionary, license |
| `/embed/entity/<id>/` | Minimal card for embedding in news sites |
| `/for-journalists/` | One page: how to use, cite, embed and report an error; contact |

### 8.2 Features for journalists (all MVP)
- **Search everything** (entities, people, terms, deadlines), with results in under 1
  second. Pressing `/` focuses the search box.
- **Source panel on every fact:** source title, primary or news, "Go to exact passage,"
  "Archived copy," evidence excerpt, last verified date, and an automated "source
  re-checked" date.
- **"As of" stamp** at the top of every page.
- **Copy citation** buttons for the page and for each fact, for example:
  `"Texas Commission on Environmental Quality," Texas Government, Mapped, last verified
  2027-01-08, https://<site>/entity/texas-commission-on-environmental-quality/
  (source: <source title>, <deep link>)`
- **Copy one-sentence explainer** button: a plain sentence a reporter can paraphrase.
- **Status badges:** Unresolved (what's pending and when) and Disputed (both versions).
- **Embeds:** "Get embed code" on each entity gives an iframe snippet; embeds show their
  own source links and "last verified" date.
- **Downloads** for every table, including all verification fields.
- **Report an error** link on every page, opening a simple form or email with the page and
  fact pre-filled.
- **Print-friendly** pages that keep source URLs visible when printed.
- **Fast on a phone on Capitol Wi-Fi:** keep page weight small and avoid heavy scripts.

### 8.3 Features for Katherine
- Edit data in spreadsheet tools; the validator catches mistakes.
- `docs/HOW_TO_UPDATE.md`: step-by-step guides for common updates ("A new person was
  appointed," "A committee chair changed," "Fixing a mistake").
- Weekly digest issue on GitHub summarizing everything that needs her attention.
- **Substack helper:** `npm run digest:substack` writes a draft list of the week's verified
  changes, with links, for her to write from. It produces facts and links only, no prose
  or opinion.

---

## 9. Design and accessibility

- Clean, neutral, newsroom-reference look. Use neutral colors (gray, deep green, or
  similar). **No red or blue for parties.**
- Readable type at 16px or larger, with high contrast. Meet **WCAG 2.2 AA** (the standard
  web accessibility guidelines).
- Every diagram has a table or list equivalent, keyboard navigation, and labels for screen
  readers.
- Works on phones first.
- No pop-ups and no auto-playing anything. If analytics are used, they must be
  privacy-friendly and cookie-free, or skipped entirely.
- Before designing, Claude Code reads the frontend-design and dataviz guidance available to
  it and follows it.

---

## 10. Build phases

Each phase ends with a **definition of done**. Claude Code checks every item and records the
result in `docs/PROGRESS.md`.

### Phase 0: Setup
Set up the project: install Astro, TypeScript, zod, Pagefind, D3 and Playwright; create the
folder structure from §4; create the GitHub repository; connect Cloudflare Workers; turn on
branch protection for `main` (requires Katherine's approval to merge); create
`docs/PROGRESS.md`.
**Done when:** `npm run dev` shows a placeholder home page; a push to a branch creates a
Cloudflare preview link; `main` is protected.
> **Prompt:** "Start Phase 0 of docs/BUILD_MANUAL.md. Walk me through anything I have to do
> myself, like creating accounts, one step at a time."

### Phase 1: Data foundation and the triple-check tools
Create all CSVs with headers; write zod schemas; build `validate`, `lint:copy`, `archive`,
`check2` (scripted checks plus the OpenAI and Gemini checkers), `review`, `review:apply`,
`check:stale`, `check:links` and `check:sources`. Test `check2` with deliberately wrong
facts (a changed number, a dropped condition, a misquoted excerpt) to prove that the
scripts and **both** checkers catch them. Write `docs/STYLE_GUIDE.md`. Test everything with **one fully worked
example entity** taken through all three checks.
**Done when:** each validator rule has a test that shows it catching a bad row; one entity
has passed checks 1–3 end to end; Katherine has done one practice check-3 review.
> **Prompt:** "Do Phase 1. When the tools are built, take one entity (the Texas Water
> Development Board) through all three checks so I can practice my check-3 review."

### Phase 2: Research and data entry (the biggest phase)
Order of work:
1. Archive the governor's and lieutenant governor's sites now (before Jan. 19).
2. Deadlines.
3. Power map offices and powers.
4. Courts.
5. The 25 entities.
6. Glossary.

Work in batches. Run check 2 after each batch, then send Katherine review files in
manageable sizes (about 30–50 items each) so check 3 doesn't pile up. Also re-check for
existing similar tools (§1).
**Done when:** every MVP row is `verified`, `unresolved` (with what's pending) or
`disputed`; no high-stakes row lacks a second source; every source is archived.
> **Prompt:** "Continue Phase 2. Work in batches and give me review files of about 40
> items at a time. Start with archiving and deadlines."

### Phase 3: Pages and features
Build every page in §8.1 (MVP ones) and every feature in §8.2 and §8.3.
**Done when:** every MVP page renders from data only (no hard-coded facts); every fact
shows a working source panel; copy-citation, embeds, downloads and search all work.

### Phase 4: Visuals
Build the power map diagram, courts diagram and an entity relationship mini-map on each
entity page, each with a table equivalent.
**Done when:** the diagrams work with keyboard and screen reader; the tables match the
diagrams; the visuals load quickly on a phone.

### Phase 5: Quality pass
- Playwright tests for every page type
- An automated test that **clicks every source link, deep link and archive link** on the
  site
- axe accessibility checks
- Mobile layout check
- Print check
- Reading-level check
- Banned-words check
- A final full re-run of check 2 (scripts plus both checker models) on all high-stakes facts
**Done when:** all tests pass with zero accessibility violations; Katherine has clicked
through the preview site on her phone.

### Phase 6: Automation and handoff
Set up the GitHub Actions in §11; write `docs/HOW_TO_UPDATE.md`; run one full simulated
"source changed" drill.
**Done when:** every scheduled job has run successfully at least once; the drill produced a
correct pull request; Katherine has walked through one update herself using the guide.

### Phase 7: Launch
Work through the launch checklist (§12), then publish.

### Phase 8: Session additions
Build the §2 "during session" list in priority order, each new table going through the same
triple-check system.

---

## 11. Automatic updates

Automation finds changes and prepares updates. Katherine's approval publishes them.

### 11.1 Scheduled jobs (`.github/workflows/`)
| Job | Session schedule | Interim schedule | What it does |
|---|---|---|---|
| `feeds.yml` | Every 6 hours | Daily | Pulls official structured data (TLC FTP bill history for bills naming MVP agencies; committee hearing notices; TEC lobby files), validates it, and publishes the labeled feeds automatically. On failure, keeps the last good version and emails Katherine |
| `source-watch.yml` | Daily | Weekly | Re-fingerprints every source in `sources.csv`. Unchanged and reachable: updates `source_last_auto_checked`. Changed or missing: opens a GitHub issue listing the affected facts |
| `draft-updates.yml` | Daily, triggered by source-watch issues | Weekly | Runs Claude Code headlessly (the official Claude Code GitHub Action) to draft the fact update (check 1), then runs `npm run check2` (scripts plus the OpenAI and Gemini checkers), then opens a pull request containing the review checklist. **Never merges** |
| `stale.yml` | Daily | Weekly | Opens or updates an issue listing rows due for re-verification |
| `links.yml` | Weekly | Monthly | Tests every source, deep and archive link; issues an alert listing failures |
| `archive.yml` | Daily | Weekly | Archives any source missing a Wayback or local copy |
| `digest.yml` | Mondays | Mondays | Posts the weekly digest issue: changes published, pull requests waiting for Katherine, stale rows, broken links, failed jobs |
| `deploy.yml` | On merge to `main` | On merge | Runs validate, build and test, then deploys. If any step fails, the deploy stops and the live site stays as it was |

Session-mode dates (when to switch schedules) live in `site.config.json`; Claude Code
updates them when special sessions are called.

### 11.2 Setup notes for Claude Code
- Check the **current** documentation for GitHub Actions scheduling and for the official
  Claude Code GitHub Action before writing the workflows. Don't rely on remembered syntax.
- Store keys (Anthropic, OpenAI and Gemini API keys, plus an Open States key if used) as
  GitHub Secrets.
- **Tell Katherine about costs before turning on `draft-updates.yml`:** it uses three paid
  APIs (Anthropic for drafting; OpenAI and Gemini for checking), each billed per use.
  Estimate the monthly cost of each from the expected number of changes, and set a
  spending limit in each account. GitHub Actions is free at this scale for public
  repositories; confirm current limits.
- Set the source-watch fingerprint to ignore page parts that change constantly (dates,
  "last updated" footers, ads) so it doesn't raise false alarms. Fingerprint the main
  content area or extracted PDF text instead.
- If `draft-updates.yml` isn't turned on, the manual fallback is the weekly prompt below.

### 11.3 Katherine's routine during session
- **When GitHub emails about a pull request:** open it, read the review checklist, click the
  source links, tick the boxes, and approve. Merging publishes. (Expect about 10–20
  minutes on a typical day.)
- **Mondays:** read the digest issue.
- **Weekly fallback prompt** (also useful anytime):
  > "Run the weekly update: check:stale, check:sources and check:links; re-verify all
  > fast-changing facts through checks 1 and 2; draft updates for anything that changed;
  > and give me one review file and a preview link."

---

## 12. Launch checklist

- [ ] Every public fact has passed all three checks, or is correctly marked `unresolved`
      or `disputed`
- [ ] Every high-stakes fact has two independent sources
- [ ] Every source, deep and archive link works (automated test passes)
- [ ] Governor and lieutenant governor pages archived before Jan. 19
- [ ] Methodology, Corrections, About (with nonpartisan statement and funding disclosure),
      For Journalists, and Data pages are live
- [ ] License shown: text and data CC BY 4.0; code MIT
- [ ] "Report an error" works and reaches Katherine
- [ ] Accessibility: zero axe violations; keyboard and screen reader tested
- [ ] Phone test on a slow connection
- [ ] All scheduled jobs have run successfully at least once
- [ ] Optional advisory read: one reporter and one former legislative staffer from each party
- [ ] Katherine gives final OK, and the site is merged to `main`
- [ ] Unlock the live site: in Cloudflare, Worker > **Access**, change "All traffic" to
      **Previews only** (Previews stay behind the sign-in). Then open the live address in a
      private browser window to confirm it loads without a sign-in

---

## 13. After launch: expansion
Reuse the same data model and the same triple-check system:
1. City of Austin, then Travis County
2. Special districts (MUDs, ISDs, river authorities)
3. The federal government
4. International comparisons

Each expansion starts with its own "leads to verify" list and its own source hierarchy.

---

## 14. Risks and how we handle them

| Risk | How we handle it |
|---|---|
| A wrong fact gets published | Triple check: scripted checks, two independent AI models from two different companies, and a human; two sources for high-stakes facts; corrections log; fast fixes |
| A checker model changes or is retired | Model names live in `site.config.json`, and each row records the model version that checked it. When a model changes, re-test with the deliberately wrong facts from Phase 1 before trusting it |
| Facts go stale | Automated stale and source-change checks; "last verified" dates shown prominently |
| Government sites move after Jan. 19 | Wayback plus local archives; deep links re-pointed through the full check process |
| Check-3 workload gets too big | Small batches; risk-based sampling for low-stakes facts; scope cut before quality is cut |
| The site is seen as partisan | Neutral copy rules, banned-words linter, symmetric descriptions, no party colors, published methodology, advisory readers |
| Automation goes wrong | Never auto-merges facts; feeds keep the last good version; failures email Katherine |
| Unexpected API costs | Cost estimate and spending limit before turning on automated drafting |
