# AI-Assisted Job Search: Setup Guide

*Living document. Last updated 2026-12-30 by Claude. See the [Changelog](#changelog) at the bottom.*

## What this is

You paste a job link to Claude. A few minutes later you have a tailored resume and cover letter in your own
Google Docs format, saved in Drive and logged in your job tracker. Every version is also saved in GitHub, so
you can always see exactly what you sent each company.

For each job, you get:

- **A Drive folder** named for the company and role. It holds a tailored resume and cover letter as Google Docs
  in your existing format.
- **A row in your Google Sheet tracker** with the job link, the folder link, and the status "Drafted - not yet applied."
- **A GitHub branch** with the job posting, your tailored resume and cover letter as text, and notes on what was
  emphasized and which gaps to watch.
- **A short list of things to check before you apply**, such as a claim to confirm or a requirement you don't fully meet.

Optionally, Claude can also search for new jobs every day and draft applications for every match, so drafts are
ready when you sit down. Every run is logged in GitHub so you can quality-check the search and tune it. You always
submit applications yourself.

### How a job becomes an application

Whether you paste the link or the daily search finds it, every job goes through the same steps and produces
the same outputs.

```mermaid
flowchart LR
  A[You paste a job link] --> C[Claude reads the posting]
  B[Daily search finds a match] --> C
  C --> D[Tailoring notes + resume + cover letter]
  D --> E[Drive folder with 2 Google Docs]
  D --> F[Row at top of tracker sheet]
  D --> G[GitHub branch app/company-role]
  B -.-> H[Search log in search-logs/]
  F -.-> I[Muse fills Date Applied + status from Gmail]
```

## What you need

| Item | Why it's needed | Where to get it |
|---|---|---|
| Claude (paid plan) | Runs the workflow and the daily search | claude.ai |
| Google Drive connector | Reads your current docs, creates folders, uploads the new docs | Claude settings, Connectors |
| Google Docs connector | Edits a drafted doc in place, so its link never changes | Claude settings, Connectors |
| Google Sheets connector | Adds rows to your tracker and reads or writes the Agent notes tab | Claude settings, Connectors |
| GitHub account + connector | Version history of every resume and cover letter, plus the search logs | github.com (free), then Claude settings |
| Your current resume as a Google Doc | Its formatting becomes the template for every tailored version | Your Google Drive |
| One cover letter you liked | Sets the voice and structure for new letters | Your Google Drive or a PDF |
| A job tracker Google Sheet | Where every application is logged | Any sheet works; Claude adds the columns |

Optional:
- **Claude in Chrome** helps Claude read job pages that only load in a browser (some Ashby and iCIMS pages).
- **A second assistant (Muse)** that reads Gmail nightly and updates the tracker. See [Working with Muse](#working-with-muse).

## One-time setup

Setup takes about 20 minutes in one Claude conversation. Do the steps in order. Claude does the building; you click a few buttons.

1. **Connect your accounts.** In Claude settings, turn on the Google Drive, Google Docs, Google Sheets, and GitHub
   connectors and sign in to each.
2. **Create an empty private GitHub repo named `resume`.** Leave out the README and .gitignore. Keep it private,
   because your resume has your phone number and email.
3. **Start a new Claude chat and paste this prompt**, with your own file and sheet names filled in:

   > Set up a GitHub repo called resume for my job search, with version control. My current resume is the Google Doc
   > "[resume doc name]" and a cover letter I like is "[cover letter doc name]". Export both as Word files into the repo
   > as format templates, and write a script that fills those templates with tailored text so every new resume and
   > cover letter keeps my exact Google Docs formatting. Store my resume as Markdown as the master copy. Make a Drive
   > folder called "Job Applications (from GitHub)" for the output. My tracker is the Google Sheet "[sheet name]": add
   > Job Link and Application Folder columns. Then write a CLAUDE.md runbook in the repo with every ID and step, so a
   > scheduled run can follow it.

4. **Check the test output.** Claude uploads a copy of your base resume to Drive. Open it and compare it with your
   original. The fonts, spacing, and section layout should match.
5. **Give Claude your writing rules**, for example "No em dashes," "Keep the resume to two pages," or "Never claim
   people management." Ask Claude to add them to the runbook so every future draft follows them.

After step 5, the system is ready. Everything Claude needs lives in the repo's runbook (`CLAUDE.md`), so any new chat
or scheduled run can pick it up.

## Everyday use

To draft an application, paste the job link into a Claude chat. Several links in one message work too; Claude processes them as a batch.

For each link, Claude:

1. Reads the full posting: responsibilities, requirements, pay, location.
2. Writes tailoring notes: which of your experiences to lead with, and where you fall short.
3. Tailors your resume by reordering bullets, rewriting the summary toward the posting's language, and reordering
   skills. Your numbers and facts stay exactly as they are.
4. Writes a four-paragraph cover letter in your voice.
5. Builds both documents in your Google Docs format, uploads them to a new Drive folder, and exports each as PDF to
   check the length (resume 2 pages, cover letter 1 page).
6. Adds a row to the top of your tracker and saves everything to GitHub on a branch `app/<company-role>`.
7. Replies with the doc links and a short list of things to check before you apply.

Useful follow-ups:

- "Change the second paragraph of the Acme cover letter to mention X." Claude edits the Google Doc in place, so the link stays the same.
- "I applied to Acme today." Claude fills in Date Applied. (If Muse is set up, it does this automatically from the confirmation email.)
- "Add Y to my base resume." Claude updates the master copy so every future application includes it.

### Application questions

Many applications ask short-answer questions ("Tell us about a dashboard project you led," "Describe an automation you
built"). Paste the question and Claude drafts an answer in your voice from your resume and the projects you've confirmed.

- If Claude doesn't have the facts for a story (for example a Clay automation that isn't on your resume), it asks you
  for the details first instead of making them up. A few words are enough: the problem, what you built, where the
  output went, and the result.
- Ask for a length ("make both one paragraph," "under 1,000 characters") and Claude trims to fit.
- Confirmed stories can become reusable projects in the runbook, so future cover letters can use them too.

## Daily automated search

A scheduled task can run the whole workflow every day. It searches for new jobs that match your criteria and drafts an
application for each one. It runs in the cloud, so your computer can be off.

To set it up, tell Claude:

> Set up a daily scheduled task at [time] my time that searches for new jobs and drafts applications for every match,
> following the CLAUDE.md runbook in my resume repo. Criteria: [functions], [seniority range], [US remote only, or your
> locations], posted in the last 5 days. Skip jobs already in my tracker. Cap it at 10 drafts per day.

**Current focus (since 2026-12-26):** marketing strategy and operations roles like your Sierra interview (lead scoring and routing, funnel
reporting, deciding where marketing should invest), ABM and demand gen strategy, GTM strategy and analytics, and AI or GTM engineering roles
that build agent-driven workflows. Pure sales ops roles (CRM admin, deal desk, sales ops support) are no longer drafted.

Choices worth making up front:

| Choice | Options | Suggestion |
|---|---|---|
| How much to draft | Every match, the top few, or a shortlist only | Every match, capped at 10 per day |
| Location | Remote only, or remote plus your metro area | Whatever you would actually accept |
| Seniority | A range of levels | One level below to one level above your current title |
| Run time | Early morning or evening | Early morning, so drafts are ready when you start the day |

### Where the search looks (learned 2026-12-05)

- **Start with sources that show how old a posting is.** Remote Rocketship's US category pages
  (`remoterocketship.com/us/jobs/revenue-operations/`, `sales-operations/`, `marketing-operations/`, and similar) list
  each job's age, remote status, and pay, and link to the original application page. On the first run, all 9 drafts came from these pages.
- **Web searches of Ashby, Greenhouse, Lever, and The Muse are a backup.** Their results show no dates and are mostly
  old or closed postings.
- **Claude now reads these pages directly from its workspace (updated 2026-12-06).** Earlier the workspace couldn't reach
  job sites, so Claude used its web-reading tool. In a scheduled run nobody is there to approve that tool for new pages,
  and it serves day-old copies. Reading the pages directly gives the exact time each job was posted and works unattended.
  If that access is ever turned off (claude.ai, Settings > Capabilities), the search falls back to the web tools.
- **RevOps Careers is the second source (added 2026-12-08).** revopscareers.com lists hundreds of new GTM and ops jobs a
  day with posting dates. Claude reads its feed directly, then finds the original application page on the company's site.
  It found 2 of the 4 drafts on Dec 8 that Remote Rocketship missed.
- **Target: 5 to 10 new jobs a day (your ask, Dec 7).** Claude searches more sources to get there, but doesn't loosen the
  fit rules just to hit the number. On quiet days the summary says how many it found and why.
- **One run per day is enough.** A second run the same day found nothing new, because listing pages update slowly.

- **Company job boards, read directly (added 2026-12-20).** A small script checks about 940 software companies' own job boards in under a minute and
  lists recent US-remote roles with exact posting dates. It found all 5 drafts on Dec 20. If you know a company you want watched, tell Claude and it can be added to the list.
- **Himalayas (added 2026-12-20).** A remote job site with posting dates and pay. It also helps Claude read postings that were blocked before.

### What each run produces

- **A push notification** with what it found, what it drafted (with folder links), what it skipped and why, and
  anything to verify. A run that finds nothing new stays quiet.
- **A search log** in GitHub at `search-logs/YYYY-MM-DD.md` (see below).
- **A short note in the Agent notes tab** of your tracker, if rows were added (see [Working with Muse](#working-with-muse)).

If one of your Google connectors is set to ask for approval on every use, the run pauses at that step. Check that the
first run went all the way through.

## Quality control: search logs

Every run writes `search-logs/YYYY-MM-DD.md` on `main`, even if nothing was drafted. Each log has:

- **Queries and sources:** every search and page used, and whether it was useful.
- **Candidates:** every posting considered, with a 1 to 5 fit score and a decision: drafted, over cap, unreadable, or
  skipped. Skips carry a reason code such as `stale`, `seniority-high`, `pay<100K`, `in-sheet`, `not-b2b-tech`, or `off-function`.
- **Feedback (Eric):** an empty section for you.

How to tune the search:

1. Open the latest log in GitHub and skim the Candidates table.
2. Write notes under **Feedback (Eric)**, or edit the Decision and Fit columns. Examples: "Skip healthcare revenue
   cycle roles," "Comp ops roles are fine, draft them," "PTC was a bad fit, stop drafting marketing-automation-admin roles."
3. The next run reads your feedback first. Lasting rules get copied into `## Learned preferences` in `CLAUDE.md`
   with the date, so they apply from then on.

See `search-logs/README.md` for the exact format.

## Working with Muse

If you have a second assistant (Muse) maintaining the tracker from Gmail, split the work so they never collide:

| | Claude | Muse |
|---|---|---|
| Adds new rows to Sheet1 | Yes, at the top | Never |
| Fills Date Applied | Only when you tell it you applied | Nightly (~11pm ET), from confirmation emails |
| Updates Status / Notes | Sets "Drafted - not yet applied" on new rows | Nightly, from confirmation, rejection, and next-steps emails |
| Changes Job Title | Never on existing rows | Never |

The two assistants talk through an **Agent notes** tab in the tracker (columns Date, From, Note):

- Claude reads the tab before each run and follows any message from Muse, unless it conflicts with the runbook's "Never" rules.
- After a run that changed something, Claude leaves one dated note signed "Claude." The note covers rows added, possible
  duplicates it noticed, and anything Muse should know.
- Tracker data stays in Sheet1, never in the notes tab. Neither assistant edits the other's notes.

A blank Date Applied with status "Drafted - not yet applied" means you haven't applied yet. Muse fills the date when
the confirmation email arrives. Job Link is the safest field for matching emails to rows.

## Rules that keep it honest

The runbook tells Claude what it may and may not change. Keep these rules in yours.

- **Never invent experience.** Claude reorders and rewords, but every number, title, date, and tool must already be
  true. Anything new, like a project you mention in chat, goes in only after you confirm it.
- **Never submit.** Claude drafts only. You read each draft and apply yourself.
- **Name the gaps.** If a posting asks for something you don't have (years of experience, a tool, managing people),
  Claude leaves it out and tells you, rather than stretching a bullet to cover it.
- **Keep the format fixed.** Company names, titles, dates, and education come from your template doc, so they can't drift between versions.
- **Writing rules** (Eric's): no em dashes in cover letters, no exclamation points, no buzzword stacking; resume is 2
  pages, cover letter is 1 page; never claim pricing/packaging, CPQ, usage-based pricing, multi-touch attribution, or people management.

Before you apply, spend two minutes on each draft:

- Read the "things to check" list Claude gave you, and fix or confirm each item.
- Open the resume and make sure it's the length you expect.
- Read the cover letter out loud once. If a line doesn't sound like you, ask Claude to rewrite it.
- After you apply, tell Claude the date (or let Muse pick it up from the confirmation email).

## Troubleshooting and tips

| Problem | What to do |
|---|---|
| Claude can't read a job page | Some boards (Ashby, iCIMS) load in the browser only. Paste the job description text into the chat, or install Claude in Chrome. |
| The daily search finds only old postings | Make sure the runbook starts with dated sources (Remote Rocketship) before web searches. Check the latest search log. |
| You get an approval prompt during a run | Claude was reading a page it hadn't seen in search results, or a connector is set to ask each time. Approve it, or change the connector to always allow. Network access for Claude's workspace is set on claude.ai under Settings > Capabilities. |
| The resume runs a page longer than expected | Ask Claude to trim the summary or drop the least relevant bullet. It edits the existing doc, so the link stays the same. |
| Formatting looks off in a new doc | Ask Claude to re-export your template doc into the repo, then rebuild that application. |
| Claude says it can't edit your sheet or docs | A connector is off for that chat. Turn on Google Sheets or Google Docs in the chat's connector settings. |
| The daily run didn't finish | Open the scheduled task's last run. A connector set to ask for approval every time will pause the run. |
| Two rows look like duplicates | Claude flags them in the Agent notes tab and leaves them alone. Muse or you confirm against Gmail. |

Tips:

- Update the master resume (`resume/base.md`) first whenever something changes at your current job, so every later draft has it.
- Tell Claude about real projects that don't fit on your resume yet, like a tool you built or an analysis you led. It
  can use them when a posting calls for them, and only those you confirmed.
- Glance at the tailoring notes in GitHub (`applications/<slug>/posting.md`) before an interview. They list what
  each company cared about and which of your experiences you led with.
- Spend five minutes a week on the search logs. That feedback is what makes the daily search better.

## Changelog

Claude adds an entry here whenever the workflow changes.

- **2026-12-30: Two more ways to read job posts.** Claude can now read Workable job boards as plain text (used by GroundTruth) and checks a company's own careers page before using a Himalayas apply link, since Himalayas-only links can need a login. SEON and Jama Software were added to the daily company sweep.
- **2026-12-27: Two more company job sites can be read directly.** Claude can now search Oracle-hosted career sites (used by Icertis) and Workday career sites (used by Clear Channel Outdoor) to get exact posting dates, so fewer listings end up marked unreadable. OfficeSpace Software's job board was added to the daily company sweep.
- **2026-12-26: Resume bullet formatting fixed.** You spotted that Sprout Social's bullets were narrower than the other jobs (a right indent at about 5 3/4").
  The cause was uneven formatting in the original resume Google Doc, which the template copies. The template and build script now give every job's bullets
  the same width and spacing, and every resume already in Drive was corrected to match. Your original Google Doc was not changed.
- **2026-12-26: Search pivot.** At your request the search now leans toward marketing strategy and operations (Sierra-style roles) and AI / GTM
  engineering roles, and skips pure sales ops. The board sweep no longer drops GTM Engineer-type titles.
- **2026-12-26: Date check for Himalayas.** Himalayas sometimes shows an old posting as new, so Claude now confirms the date on the company's own posting.
  It can also read Jobvite boards (used by Anthology / Blackboard). No drafts that day (holiday lull).
- **2026-12-25: Your Manager promotion is on the resume.** Crescendo now shows both titles, Manager, Marketing Strategy & Analytics on top
  and Sr. Analyst, GTM Strategy & Ops below, the same way Sprout shows your two titles. The resume template and builder were updated to match.
  Barks for Hope was added to Volunteering, plus a new AI Tools line and a GTM Brain bullet. Whitebox was dropped to make room. To make room, a few older bullets were shortened and the Sprout QBR bullet was dropped.
- **2026-12-23: New posting reader.** Claude can now read JobScore career boards (used by Finalsite) directly, with posting dates.
- **2026-12-20: Company board sweep and Himalayas.** The daily search now checks about 940 company job boards directly and uses Himalayas as another dated source.
  5 applications drafted (ServiceTitan x2, Ping Identity, Fieldwire, Skillsoft).
- **2026-12-19: Layout fix built in, and wider title matching.** The resume builder now keeps each job title with its bullets, so a title should
  no longer be left alone at the bottom of page 1. The search also reads more Remote Rocketship category pages and looks for "strategy" and
  "insights" titles, which is how it found Rithum. 6 applications drafted (Rithum, Avetta, Databento, RTA, Wrapbook, Eve).
- **2026-12-18: Layout check and more job sites.** Claude now checks that a job title is never left alone at the bottom of page 1 of your resume,
  and can read postings hosted by Fortive companies and on Paycor. 10 applications drafted, the daily cap.
- **2026-12-16: Remote Rocketship fallback.** While Remote Rocketship blocks direct downloads, the daily run reads its recent stored copies
  through web search instead.
- **2026-12-13: ABM and Demand Gen roles added.** The search now includes account-based marketing and demand generation roles,
  as you asked. Roles about target accounts, scoring, pipeline and SDR handoff rank highest. Roles that are mostly ad buying get a
  lower fit score and a Verify flag, and content, brand or events roles are skipped. Also fixed a RevOps Careers download problem
  that was silently dropping about half of its pages. The rerun drafted 3 applications (YCharts, UpMetrics, SimpliGov).

- **2026-12-13: Wider date window.** The daily search now looks at roles posted in the last 5 days instead of 3, as you asked.
  Each run checks the whole 5 days, so a role it missed the first time can still be picked up. The Dec 13 run (a Sunday) found 0 matches.

- **2026-12-12: Company career sites searchable.** Claude can now search the career sites UKG, Lumen and Qlik use (Eightfold)
  directly, so roles found on job boards can be traced to the original posting. 6 applications drafted (Stripe, Qlik, UKG, Intellistack, Lumen, TRM Labs).
- **2026-12-10: Two more job sites readable.** Claude can now read postings hosted on SmartRecruiters and Kula, and checks
  "remote" postings for state or city limits before drafting. 4 applications drafted (ServiceNow, Zscaler, Dropbox, ZipRecruiter).

- **2026-12-08: New source and daily target.** Added RevOps Careers as a second dated source, and set the 5 to 10 jobs a
  day target you asked for through Muse. Added a page-count check when a tailored resume gains a bullet. 4 applications
  drafted (Silverfort, Twilio, Xplor, TJM Labs), and a Givebutter row added at Muse's request.
- **2026-12-07: More ways to read postings.** Claude can now read job pages hosted on Rippling directly, and can check
  the job boards of a few hundred software companies for brand-new roles as a backup source. 1 application drafted (Nerdio).
- **2026-12-06: Exact posting dates.** The daily search reads Remote Rocketship and the job boards directly from Claude's
  workspace, which gives exact post times and works without approval prompts. 3 applications drafted.
- **2026-12-05: Muse coordination.** Added the Agent notes tab in the tracker as a message board with Muse. Claude
  reads it before each run and leaves a dated note after runs that add rows. Muse owns Date Applied and email-driven status updates.
- **2026-12-05: Application questions.** Claude drafts short answers to application questions from confirmed facts,
  and asks for details when a story isn't on file.
- **2026-12-05: Search logs and feedback loop.** Every daily run writes `search-logs/YYYY-MM-DD.md` with queries,
  candidates, fit scores, and skip reasons. A Feedback section and `## Learned preferences` in `CLAUDE.md` carry your tuning forward.
- **2026-12-05: Dated sources first.** The search now starts with Remote Rocketship category pages, which show posting
  age, because web search results for ATS sites were mostly stale or closed.
- **2026-12-05: First daily run.** 9 applications drafted. All resumes exported at 2 pages and all cover letters at 1.
- **2026-12-05: Guide created** from the original PDF setup guide and moved into the repo as a living document.
