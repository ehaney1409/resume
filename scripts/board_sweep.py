#!/usr/bin/env python3
"""List recent US-remote ops / GTM / marketing postings straight from company job boards.

Usage: python3 scripts/board_sweep.py [days]      (default 6)
Reads scripts/boards.txt, one "<gh|ash|lv> <slug>" per line, and calls the public
Greenhouse, Ashby and Lever posting APIs with curl. Add a line when a run finds a new board.
"""
import concurrent.futures as cf, datetime as dt, json, pathlib, re, subprocess, sys

URL = {"gh": "https://boards-api.greenhouse.io/v1/boards/{}/jobs",
       "ash": "https://api.ashbyhq.com/posting-api/job-board/{}",
       "lv": "https://api.lever.co/v0/postings/{}?mode=json"}
KEEP = re.compile(r"rev(enue)? ?op|revops|sales (op|strat|plan|analy)|marketing|growth|gtm|go[- ]to[- ]market|demand|"
                  r"\babm\b|account[- ]based|revenue|commercial|business (op|analy|system)|strateg|insights|field op|territor|"
                  r"compensation|crm|salesforce|\bicp\b|segmentation|pipeline|renewal|operations (analyst|manager|lead)|orchestrat|"
                  r"\bai\b.{0,20}(gtm|ops|operations|automation|enablement)|agentic|automation", re.I)
# GTM / RevOps engineering titles are in scope (2026-12-26), so "engineer" in these phrases is not a reason to drop.
GTM_ENG = re.compile(r"(gtm|go[- ]to[- ]market|revops|rev(enue)? ?op\w*|revenue|growth|marketing|sales|business systems|\bai\b)( ops| operations| systems| automation)? engineer(ing)?", re.I)
DROP = re.compile(r"\b(director|vp|vice president|head|chief|intern|internship|coordinator|junior|jr|developer|architect|"
                  r"engineer|engineering|executive|representative|counsel|accountant|recruiter|designer|writer|scientist|"
                  r"nurse|product manager|content|creative|social|events?|field marketing|product marketing|brand|legal)\b", re.I)
US = re.compile(r"united states|\busa?\b|north america|\bamer", re.I)
NOT_US = re.compile(r"canada|\buk\b|united kingdom|india|europe|emea|apac|poland|germany|france|spain|brazil|mexico|ireland|"
                    r"singapore|australia|israel|latam|argentina|colombia|philippines|japan|netherlands|portugal|vietnam", re.I)


def fetch(line):
    kind, slug = line.split()
    out = subprocess.run(["curl", "-s", "-m", "25", "--retry", "2", URL[kind].format(slug)], capture_output=True, text=True).stdout
    try:
        d = json.loads(out)
    except ValueError:
        return []
    if kind == "gh":
        return [(slug, j["title"], j["location"]["name"], (j.get("first_published") or j["updated_at"])[:10], j["absolute_url"])
                for j in d.get("jobs", [])]
    if kind == "ash":
        return [(slug, j["title"], f"{j.get('location')}{' [remote]' if j.get('isRemote') else ''} {j.get('workplaceType') or ''}",
                 j["publishedAt"][:10], j["jobUrl"]) for j in d.get("jobs", [])]
    if not isinstance(d, list):
        return []
    return [(slug, j["text"], f"{(j.get('categories') or {}).get('location', '')} {j.get('workplaceType', '')}",
             dt.datetime.fromtimestamp(j["createdAt"] / 1000, dt.timezone.utc).strftime("%Y-%m-%d"), j["hostedUrl"]) for j in d]


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    lines = [x for x in (pathlib.Path(__file__).parent / "boards.txt").read_text().splitlines() if x.strip() and x[0] != "#"]
    with cf.ThreadPoolExecutor(12) as ex:
        jobs = [j for r in ex.map(fetch, lines) for j in r]
    hits = set()
    for slug, title, loc, date, url in jobs:
        if date < since or not KEEP.search(title) or DROP.search(GTM_ENG.sub(' ', title)):
            continue
        if not (re.search(r"remote|distributed|anywhere", loc, re.I) or US.search(loc)) or (NOT_US.search(loc) and not US.search(loc)):
            continue
        hits.add((date, slug, title.strip(), loc[:70], url))
    print(f"{len(lines)} boards, {len(jobs)} postings, {len(hits)} title matches since {since}", file=sys.stderr)
    for h in sorted(hits, reverse=True):
        print(" | ".join(h))


if __name__ == "__main__":
    main()
