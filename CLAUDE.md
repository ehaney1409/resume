# Eric Haney job search: runbook

This repo holds Eric's resume, per-job applications, and the tooling that turns
Markdown into Google Docs in his exact format. Follow this file for any
"find jobs" or "draft an application" task, including the daily scheduled run.

## Fixed IDs

| What | ID / URL |
|---|---|
| GitHub repo | ehaney1409/resume (private). `main` = base resume + tooling. One branch per application. |
| Tracking sheet "Job Applications - Eric Haney" | spreadsheet `1RtnHYAQ1ywDtrgvBWifWq6xgPSvbbuQ3lmz3IoLSFz8`, tab `Sheet1` (sheetId 0) |
| Drive parent folder "Job Applications (from GitHub)" | `1Wh81umSnoyywUA4NpUl5A_J5GjI2SWD0` |
| Source Google Docs (format masters, read-only) | Resume `1CVs8_sRZJoobd2qrEvY3tWlmsnJHRLJXi7_gfR5GBS4`, Cover letter `1aes0TNkWs_KZAtpYTOV-QM6d5UJfaIcoqR9HpwaObsg` |

Sheet columns: A Date Applied | B Company | C Job Title | D Status / Notes | E Job Link | F Application Folder.
Row 1 is the header. Newest rows go at the top (row 2).

## Search criteria (daily run)

- Functions: Revenue Operations, Sales Operations, Marketing Operations, GTM Strategy & Operations,
  GTM/Revenue/Marketing Analytics, GTM Systems / Business Systems (GTM), ABM (account-based marketing), and Demand Generation
  (ABM and Demand Gen added 2026-12-13 at Eric's request).
  - ABM / Demand Gen fit: strongest where the role is about target-account selection, ICP and account scoring, segmentation,
    pipeline targets, channel/budget allocation, funnel analytics, or SDR/BDR alignment (Eric's Monte Carlo and Crescendo work).
    Score lower (fit 2-3) and flag "Verify" when the role is mainly hands-on paid media buying, MAP campaign building, or
    multi-touch attribution. Skip as `off-function` when the core is content, creative, brand, events, or field marketing.
- **Focus (pivot 2026-12-26, Eric's call):** lean toward roles that match his current Manager, Marketing Strategy & Analytics job and his AI-first work.
  - Score highest (fit 4-5): Marketing Strategy & Operations / Marketing Strategy & Analytics, marketing-to-sales funnel ops (lead scoring and routing,
    funnel stages and SLAs, funnel and pipeline reporting by segment, where marketing should invest), ABM / demand gen *strategy*, ICP and segmentation,
    GTM Strategy & Ops, RevOps with a marketing or strategy tilt, and GTM / marketing analytics. Benchmark: Sierra's "Marketing Strategy & Operations"
    (Ashby 375aac8b, Eric is interviewing for it): own lead flow from Marketing to Sales, automate program ops with AI tooling, standardize funnel data,
    own funnel reporting, recommend investment from pipeline analysis.
  - Also in scope, scored up when the work is agentic or AI-first: GTM Engineer, AI GTM Operations, GTM / RevOps / marketing systems builder roles
    (Clay, LLM workflows, automation, Salesforce data flows). Score 2-3 and flag "Verify" when the core is front-end web development (HTML/CSS/JS,
    Webflow builds) or production software engineering. `board_sweep.py` keeps GTM / RevOps / marketing / AI "engineer" titles since 2026-12-26.
  - Narrowed out: pure Sales Operations roles. Skip as `off-function` when the core is sales ops support, CRM / Salesforce admin, deal desk, order
    management, or comp administration. A sales ops-titled role that is mainly GTM planning (territory, capacity, segmentation) can still count, at fit 2-3.
- Seniority: Senior Analyst, Lead Analyst, Manager, Senior Manager. Skip Director/Head/VP, and skip junior or associate roles.
- Location: **US remote only.** Skip hybrid or onsite roles, and any listing restricted to non-US locations.
- Fresh: posted in roughly the last 5 days, still open (widened from 3 days on 2026-12-13 at Eric's request).
  Each run looks at the whole 5-day window, not just what is new since the last run, so a role found late still counts.
  Postings already skipped in an earlier log for a reason other than `stale` stay skipped unless the posting changed.
- Prefer B2B SaaS / tech. Skip staffing agencies, contract roles, and roles below roughly $100K when pay is listed.
- Skip anything already in the sheet: match on Job Link (column E), or Company + Job Title.
  Also skip companies with a rejection in the last 60 days for the same title.
- Draft an application for **every** match, up to 10 per run (best fit first). If more than 10
  matches are found, add the rest as rows with status "Found - not drafted (over daily cap)".

### Where to search

Start with the sources that show posting age (learned 2026-12-05). Search-engine results for ATS
sites carry no dates and are mostly stale or closed.

1. Remote Rocketship US category pages, with WebFetch: `https://www.remoterocketship.com/us/jobs/<slug>/`
   for slugs `revenue-operations`, `senior-revenue-operations`, `revenue-operations-analyst`,
   `sales-operations`, `marketing-operations`. They list relative post age, US-remote status and pay. Each job
   page (`/us/publicjobs/company/...`) has the full description and the original ATS apply link. Use that
   ATS link as the Job Link. (`gtm-strategy` and `marketing-analytics` slugs 404.)
   **Best method (learned 2026-12-06): fetch these pages from the shell with curl**, not WebFetch. In scheduled runs
   WebFetch refuses any URL that hasn't appeared in a search result, and its copies are cached for a day or more. Each RR
   page embeds its jobs as JSON in `<script id="__NEXT_DATA__">` at `props.pageProps.initialJobOpenings` (fields
   `created_at`, `roleTitle`, `company.name`, `url` = ATS link, `salaryRange`, `salaryEstimate`, `employmentType`,
   `locationType`). Read pages 1-3 with `?page=N`. Extra slugs that work: `sales-operations-manager`, `business-operations`,
   `sales-operations-analyst`, `senior-sales-operations`, `business-systems-analyst`, `sales-analyst`, `marketing-analyst`.
   (`sales-strategy`, `go-to-market`, `gtm-operations`, `revenue-strategy` also 404.)
   Also works (2026-12-07): `senior-marketing-operations`, `senior-sales-operations-manager`. 404 or redirect:
   `marketing-operations-manager`, `revenue-operations-manager`, `gtm-strategy-operations`.
   Also works (2026-12-08): `revenue-analyst`, `senior-sales-operations-analyst`, `business-operations-manager`,
   `senior-business-analyst`, `crm-manager`, `senior-business-operations` (low yield, mostly healthcare/gov BAs).
   ABM / Demand Gen slugs (2026-12-13) that work: `demand-generation-manager`, `senior-demand-generation-manager`, `growth-marketing`,
   `senior-marketing-manager` (broad), `field-marketing-manager` (mostly skips). 404: `demand-generation`, `senior-demand-generation`,
   `account-based-marketing`, `account-based-marketing-manager`, `abm`, `abm-manager`, `abm-marketing-manager`, `growth-marketing-manager`,
   `demand-generation-specialist`, `marketing-programs-manager`.
1b. **RevOps Careers (learned 2026-12-08), second source, high yield.** revopscareers.com is a WordPress job board with a
   public API: curl `https://revopscareers.com/wp-json/wp/v2/job-listings?per_page=100&page=N` (newest first, ~800 listings
   per day; read pages until `date` is older than 5 days, about 90 pages on 2026-12-13). **Fetch at most ~6 pages at a time with retries
   and add `&_fields=id,date,link,title,meta,content`**: 30+ parallel requests silently drop about half the pages (learned 2026-12-13). Fields: `date`, `title.rendered`, `meta._company_name`,
   `meta._job_location`, `meta._remote_position`, `meta._job_salary`, and `content.rendered` (an AI summary with location and
   requirements). It found Silverfort and Xplor on 2026-12-08, which Remote Rocketship missed. It does not link to the ATS, so
   find the original posting on the company's careers page (Silverfort uses Comeet on silverfort.com/careers; Xplor's board is
   `ats.rippling.com/clubessential-holdings-cjb/jobs`). Its summaries say "remote" loosely; confirm on the original page.
   growthtalent.org `/jobs/marketing-ops` and `/jobs/data-analytics` job pages carry `datePosted` in JSON-LD (small, MOps-heavy).
1c. **Company board sweep (learned 2026-12-20), highest yield that day: run it first.** `python3 scripts/board_sweep.py 6` reads about 940 Greenhouse, Ashby and
   Lever boards listed in `scripts/boards.txt` in under a minute and prints recent US-remote title matches with exact posting dates. It found all 5 drafts on 2026-12-20
   (ServiceTitan x2, Ping Identity, Fieldwire, Skillsoft). Add a `<gh|ash|lv> <slug>` line whenever a run finds a new board. "[remote] Hybrid" means hybrid: skip.
1d. **Himalayas (learned 2026-12-20).** Public API with dates, pay and full descriptions: curl
   `https://himalayas.app/jobs/api/search?q=<title>&country=US&sort=recent&page=N` (20 per page; `pubDate` is epoch seconds and can be later than the ATS date).
   It also carries readable text for Workday postings that block us (EverCommerce, AutoStore), so check it before marking a posting unreadable.
2. Then WebSearch (send several queries in one turn) to fill gaps, for example:
- `site:jobs.ashbyhq.com "revenue operations" manager remote`
- `site:job-boards.greenhouse.io "sales operations" manager remote`
- `site:jobs.lever.co "marketing operations" manager remote`
- `"GTM strategy" operations manager remote job` and The Muse (`site:themuse.com/jobs`)
Vary titles across RevOps / SalesOps / MarketingOps / GTM Strategy & Ops / GTM Analytics.

### Reading a posting (Ashby pages need JavaScript)

- Ashby: `https://jobs.ashbyhq.com/<org>/<id>` returns only the title. Use the board API
  `https://api.ashbyhq.com/posting-api/job-board/<org>?includeCompensation=true` with WebFetch and a prompt
  naming the job id. The feed is paged by WebFetch offsets, so keep reading until the id is found.
- Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<org>/jobs/<id>`
- Lever: `https://api.lever.co/v0/postings/<org>/<id>`
- Rippling (`ats.rippling.com/<board>/jobs/<id>`, common on RR): curl the page; `__NEXT_DATA__` > `props.pageProps.apiData.jobPost`
  has `description`, `workLocations`, `payRangeDetails`, and `createdOn` (learned 2026-12-07; `createdOn` can be days earlier
  than RR's `created_at`, so note both).
- Optional gap-filler (2026-12-07): sweep the Greenhouse `boards-api.../boards/<org>/jobs` and Ashby board APIs for a list of
  B2B SaaS companies, filtering titles and `first_published` / `publishedAt`. ~330 boards found no new in-criteria US-remote roles
  on its first try, so it's a backup, not a primary source.
- Workable (`apply.workable.com/<acct>/j/<code>`): curl `https://apply.workable.com/api/v2/accounts/<acct>/jobs/<code>` for
  `published`, `workplace`, `description`, `requirements` (learned 2026-12-08).
- SAP SuccessFactors boards (e.g. `jobs.dfinsolutions.com`): curl `/search/?q=<keyword>` for job links; each job page has the
  full description and a posted date (learned 2026-12-09). Oracle HCM boards (e.g. Sinch, `*.fa.ocs.oraclecloud.com`): the REST
  search did not return US jobs on 2026-12-09, so treat those postings as unreadable if not found.
  It did work for Icertis on 2026-12-27: curl `https://<host>/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList`
  `&finder=findReqs;siteNumber=CX_1,keyword=<kw>,limit=25,sortBy=POSTING_DATES_DESC` returns `PostedDate` and `WorkplaceType`. Workday boards: POST JSON
  `{"appliedFacets":{},"limit":20,"offset":0,"searchText":"<kw>"}` to `https://<co>.wdN.myworkdayjobs.com/wday/cxs/<co>/<site>/jobs`, then GET
  `.../<site>/job/<path>` for the description and `startDate` (Clear Channel Outdoor, 2026-12-27).
- SmartRecruiters (`jobs.smartrecruiters.com/<co>/<id>-...`): curl `https://api.smartrecruiters.com/v1/companies/<co>/postings/<id>`
  for `releasedDate`, `location.remote`, and `jobAd.sections` (learned 2026-12-10). Kula boards (`careers.kula.ai/<co>/<id>-...`,
  e.g. Invoca) carry a JSON-LD JobPosting with `datePosted`, `baseSalary` and location limits.
- Check state or metro limits in the posting body even when it says remote: INNERGY (state list without MD) and Invoca
  (within ~2 hours of named metros) were skipped on 2026-12-10 for this.
- UKG postings (`apply.ukg.com/careers/job/<id>`) and Lumen (`careers.lumen.com/careers/job/<id>-...`): curl the page for a JSON-LD
  JobPosting with `datePosted` and location. freehire.me `/api/v1/go/<slug>` links redirect to the employer's ATS URL (learned 2026-12-11).
- Eightfold career sites (UKG `apply.ukg.com`, Lumen `careers.lumen.com`, Qlik `qlik.eightfold.ai`): search with curl
  `https://<host>/api/pcsx/search?domain=<company>.com&query=<title>&location=&start=0` (returns job ids, `postedTs`, location); the job page
  `/careers/job/<id>` has a JSON-LD JobPosting. `/api/apply/v2/jobs/<id>?domain=<company>.com` also works on qlik.eightfold.ai (learned 2026-12-12).
- More ATS readers (learned 2026-12-15): Breezy HR (`<co>.breezy.hr`): curl `https://<co>.breezy.hr/json` for `published_date`,
  remote details and salary. UKG / UltiPro boards (`recruiting.ultipro.com/<tenant>/JobBoard/<board>/`): POST
  `.../JobBoardView/LoadSearchResults` with JSON `{"opportunitySearch":{"Top":50,"Skip":0,"QueryString":"<kw>","OrderBy":[{"Value":"postedDateDesc","PropertyName":"PostedDate","Ascending":false}],"Filters":[]}}`;
  the OpportunityDetail page embeds the description and `PostedDate`. ClearCompany (TimelyCare): the careers page loads site id
  `data-site-id`; curl `https://careers-api.clearcompany.com/v1/<siteId>` for all postings with full descriptions (no posted date).
  iCIMS job pages (`?in_iframe=1`) carry a JSON-LD `datePosted`.
- On 2026-12-15 Remote Rocketship returned a Cloudflare "Just a moment" challenge (403) to every curl request, and WebFetch only had
  a Dec 10 cached copy. Don't try to get around the challenge; lean on RevOps Careers plus company ATS APIs that day and retry RR next run.
  Still blocked on 2026-12-16. That day a WebSearch like `remoterocketship revenue operations manager remote` returned RR category URLs, and
  WebFetch on those returned stored copies only a few hours old (`/us/jobs/revenue-operations/`), which surfaced Fivetran. Worth one try each run.
- More boards (learned 2026-12-18): Fortive companies (Provation, Accruent, ServiceChannel, Gordian) use Eightfold at `fortive.eightfold.ai` (same
  `/api/pcsx/search?domain=fortive.com` call). Paycor boards: curl `https://recruitingbypaycor.com/career/CareerHome.action?clientId=<id>` for links, then the
  `JobIntroduction.action` page for the text (no posted date). Ashby org names can contain spaces (`8090%20Solutions%20Inc`). A company's careers page usually reveals its ATS slug.
  RR job pages are refused by WebFetch in scheduled runs; use the ATS link shown on the RR category page.
- RR category URLs via search (learned 2026-12-19): a WebSearch phrased like `"remote sales operations jobs in the US (December 2026)" remoterocketship` (mode extended)
  returns many category URLs that WebFetch can then open. Always check the `retrieved_at` date; some copies are weeks old. Worth opening each run: `/us/jobs/saas/` (found Rithum,
  whose title has no ops keyword), `/us/jobs/demand-generation-manager/`, `/us/jobs/operations-analyst/`, and the no-www `remoterocketship.com/jobs/sales-operations-manager`,
  `/jobs/revenue-operations-analyst`, `/jobs/marketing-operations`. Also include "insights", "strategy" and "ICP" in title filters.
  Since 2026-12-26 also search "marketing strategy", "GTM engineer", "AI operations" and "marketing engineer" (Himalayas terms, web search).
- Paylocity (learned 2026-12-19): the company's `recruiting.paylocity.com/recruiting/jobs/All/<guid>/<name>` page has `window.pageData` JSON with `JobId` and `PublishedDate`;
  the posting is `/Recruiting/Jobs/Details/<JobId>`. JazzHR (`<co>.applytojob.com`) pages carry a JSON-LD `datePosted`. Phenom sites (careers.cisco.com) have JSON-LD on `/global/en/job/<id>`.
- Jobvite boards (`jobs.jobvite.com/<co>/job/<id>`, e.g. Anthology / Blackboard): curl the page for a JSON-LD JobPosting with `datePosted` and `baseSalary`. Himalayas `pubDate`
  can be two months later than the ATS date (Anthology: Oct 22 vs Dec 24), so confirm the date on the original posting (learned 2026-12-26).
- JobScore boards (`careers.jobscore.com/careers/<co>`, e.g. Finalsite): curl `https://careers.jobscore.com/jobs/<co>/feed.json` for every posting with full
  description, location, remote flag and `opened_date` (learned 2026-12-23).
- Workable boards also serve Markdown (learned 2026-12-30): curl `https://apply.workable.com/<acct>/jobs.md` lists every opening with posted date, pay and
  remote flag, and `/jobs/view/<code>.md` has the full text (GroundTruth; the JSON API returned 429). Breezy boards (`<co>.breezy.hr/json`) found Drips' original
  posting behind a Himalayas "originally posted on Himalayas" listing; check the company careers page before using a Himalayas apply link (Improvado's needed a login).
- Workday job pages often return 429 to curl; read the Remote Rocketship job page (`/us/publicjobs/company/...`) instead.
- If WebFetch refuses an API URL (not seen in search results), call the same API with curl from the shell; it worked
  on 2026-12-06. Greenhouse's `first_published` and Ashby's `publishedAt` give the exact posting date. A 404 means closed.
- If a posting can't be read after reasonable tries, add a row "Found - posting unreadable" and move on.

## Per-application workflow

Slug: `<company>-<role>` lowercase, hyphens (e.g. `amplitude-marketing-analytics-manager`).

1. `git checkout main && git pull`, then `git checkout -b app/<slug>`.
2. `cp -r applications/_template applications/<slug>`. Fill `posting.md`: front matter, a
   summary of responsibilities and requirements, compensation, location, and "Tailoring notes" (what to
   lead with, plus gaps).
3. `cp resume/base.md applications/<slug>/resume.md` and tailor it (rules below).
4. Write `applications/<slug>/cover-letter.md` (rules below).
5. Build:
   `python3 scripts/make_docx.py resume applications/<slug>/resume.md "build/Eric Haney Resume - <Company>.docx"`
   `python3 scripts/make_docx.py cover-letter applications/<slug>/cover-letter.md "build/Eric Haney Cover Letter - <Company>.docx"`
   (needs `pip install --break-system-packages python-docx`). Files must be under the working
   directory, not /tmp, to upload by file reference.
6. Drive: create folder `<Company> - <Job Title>` inside the parent folder, then upload both .docx files
   with `create_file` (contentMimeType = the .docx type, base64Content = `sha256:<hash>:<abs path>`,
   parentId = new folder). They convert to Google Docs. Titles: `Eric Haney Resume - <Company>`,
   `Eric Haney Cover Letter - <Company>`.
7. Verify: export each doc as PDF (`download_file_content`, application/pdf), check it with `pdfinfo`/`pdftoppm`.
   The resume should be 2 pages and the cover letter 1 page.
8. Sheet: insert a row at index 1 (`insert_dimension`, ROWS 1-2, inheritFromBefore false), then write
   A2:F2 = ["", Company, Job Title, "Drafted - not yet applied (auto YYYY-MM-DD)" or
   "Drafted - not yet applied (resume + cover letter ready)" for manual requests, job URL, folder URL].
9. Append a `## Links` section (folder + both doc URLs) to `posting.md`, commit, and push the branch:
   `git -c push.negotiate=true push -u origin app/<slug>`.
   Commit author: Eric Haney <erichaney17@gmail.com>.

To revise an existing application, edit the Google Doc in place with the Google Docs connector
(same link), and update the Markdown on its branch to match.

## Resume tailoring rules

- **Never invent experience, tools, titles, dates or metrics.** Reorder bullets, sharpen wording toward
  the posting's language, rewrite the summary, and reorder skills. Keep every number exactly as in base.md.
- Base resume fills 2 pages almost exactly. If you add a bullet (e.g. a stated project), trim elsewhere (shorter summary,
  or a long older bullet) and check the page count with `soffice --headless --convert-to pdf` before uploading (2026-12-08).
- After upload, check that page 1 of the exported resume does not end on the "Sales Operations Analyst" title line. If it does, set `keepWithNext`
  on that paragraph in the Google Doc with `update_doc` (2026-12-18). `make_docx.py` sets this since 2026-12-19, so this is now a check, not a routine fix.
- Experience bullets must all share one format: 24 pt right indent, single spacing, 1 pt above, 0 below (Eric, 2026-12-26). The original Google Doc had
  a 56 pt right indent on Sprout's bullets and uneven spacing elsewhere. The master .docx was fixed and `make_docx.py` enforces it, and also keeps each
  role heading with its first bullet. When checking an export, also make sure no role heading sits at the bottom of page 1 with only one bullet under it.
- Keep exactly 7 bullet lists (4 roles + Crescendo's second title + Sprout's second title + Additional Information), or
  `make_docx.py` will refuse to build. Company names, titles, dates and education come from the master .docx.
  Since 2026-12-25 Crescendo shows two titles: Manager, Marketing Strategy & Analytics (12/2026 - Present, 3 bullets) above
  Sr. Analyst, GTM Strategy & Ops (06/2026 - 12/2026). Whitebox was dropped the same day (Eric's call). Application branches made before 2026-12-25 only build with the old master.
- The Manager bullets use facts Eric stated on 2026-12-25: demand gen and ICP refinement across 18,000 target accounts, and an ABM strategy
  (in progress) prioritizing 4 key industries identified from internal data and 8 competitors. A third bullet (stated 2026-12-25): building a version-controlled GTM
  "Brain" in GitHub that updates daily through agentic monitoring of data, part of Crescendo's push to become AI-first across all departments. Keep "Building" present tense until Eric says these launched,
  and don't add data sources, tools or results for the GTM Brain beyond what Eric states. Don't add Manager-role duties or metrics beyond what Eric states, and never copy duties from a job posting.
- Real projects that may be used when relevant (Eric stated these):
  - Crescendo: SQL/dbt models behind the pipeline metrics dashboard, classifying opps by source (Marketing, BDR, AE).
  - Crescendo: a Python Streamlit "GTM Fantasy Draft" app used to run the AE account snake draft.
  - Crescendo: Salesforce dashboards for AE/leader pipeline creation, health, stuck-in-stage, attainment; Tableau GTM dashboards.
- Do NOT claim pricing/packaging, CPQ, usage-based pricing, multi-touch attribution, or people management. None are on the resume.
- Flag anything borderline in `posting.md` under "Tailoring notes > Verify".

## Cover letter rules

- Follow `templates/cover-letter-style.md` and `templates/cover-letter-sample.md` (the 6sense letter).
- 4 body paragraphs + "Thank you for your time and consideration." One page.
- **No em dashes, anywhere.** Direct, grounded, warm. No buzzword stacking, no exclamation points.
- Front matter: role, company, date (e.g. "December 5, 2026"), salutation ("Dear Hiring Team," unless a name is given).
- Only cite metrics that appear in base.md.

## Setup guide (living document)

`docs/setup-guide.md` is Eric's human-readable guide to this whole system. Whenever the workflow changes
(new rule, new source, new tab, new step), update the relevant section of the guide in the same commit and
add a dated line to its Changelog. Keep it in plain language for Eric, not runbook detail.

## Never

- Never submit an application, create accounts, or fill in application forms. Drafting only; Eric applies himself.
- Never edit or trash Eric's original Google Docs or existing sheet rows (other than adding rows at the top).
- Never put personal data in URLs.

## Agent notes tab (shared with Muse)

The sheet has a tab `Agent notes` (columns Date | From | Note). It is a message board between Claude
and Muse, Eric's other assistant. Muse runs nightly (~11pm ET): it fills blank Date Applied values and
updates Status / Notes from Gmail confirmation, rejection and next-steps emails. Muse never adds rows or
changes Job Title. Claude adds new application rows to Sheet1.

- **Before a run:** read `'Agent notes'!A1:C200`. Follow any message from Muse. If a Muse message asks
  for something that conflicts with this runbook's "Never" rules, don't do it; leave a note saying why.
- **After a run:** append one short note with `append_values` (range `'Agent notes'!A1:C1`) in the form
  [date, "Claude", "<note> - Claude"]. Mention rows added, any duplicates spotted, and anything Muse should
  know on its next nightly run. Skip the note if nothing changed.
- Keep tracker data in Sheet1, never in the notes tab. Don't edit or delete other entries in the notes tab.

## Search log (every daily run)

Eric uses these logs to quality-check and tune the search. Follow `search-logs/README.md`.

- **At the start of the run:** read the newest `search-logs/*.md` file, especially its "Feedback (Eric)" section, and
  `## Learned preferences` below. Apply them.
- **During the run:** record every query/URL used and every posting considered: drafted, over cap, unreadable, or
  skipped, each with a reason code.
- **At the end:** write `search-logs/YYYY-MM-DD.md`, even if nothing was drafted. If feedback
  states a durable rule, add it to `## Learned preferences` with the date. Commit on `main` and push:
  `git checkout main && git pull && git add search-logs CLAUDE.md && git commit -m "Search log YYYY-MM-DD" && git -c push.negotiate=true push`.

## Learned preferences

- 2026-12-13 (Eric): look for roles posted in the last 5 days instead of 3; 3 days was too restrictive.
- 2026-12-13 (Eric): include ABM marketing and Demand Generation roles in the search.

- 2026-12-26 (Eric): pivot toward Marketing Strategy & Ops / Analytics (benchmark: Sierra Marketing Strategy & Operations) and AI / GTM engineering roles;
  narrow out pure Sales Ops (CRM admin, deal desk, sales ops support). Details under Search criteria > Focus.

- 2026-12-07 (Eric, relayed by Muse in Agent notes): aim for 5-10 new jobs added per day. Search more sources to reach this;
  don't loosen the fit criteria to hit the number. If a run finds fewer, say so in the summary and log.

<!-- Durable rules from Eric's feedback in search logs. Format: - (YYYY-MM-DD) rule -->

## End of a daily run

Write the search log (above), then send a short summary message: how many matches were found, which were drafted (company, title, folder link),
any that were skipped and why, and any "Verify" flags Eric should check before applying.
