# Search logs

One file per daily run: `search-logs/YYYY-MM-DD.md`. Every run writes it, even when nothing
was drafted. The point is quality control. Eric reviews what the search saw and why each
posting was drafted or skipped, then the criteria in `CLAUDE.md` get tuned.

## File format

```
# Job search log: YYYY-MM-DD

## Summary
- Candidates reviewed: N | Drafted: N | Over cap: N | Skipped: N
- Notes on what worked or failed in the search itself (blocked sources, rate limits, etc.)

## Queries and sources
| # | Source | Query or URL | Useful? | Notes |

## Candidates
| Decision | Fit | Company | Title | Posted | Location | Pay | Link | Reason |

## Feedback (Eric)
<!-- Mark up the Candidates table or write notes here. Examples:
     - "Skip healthcare revenue cycle roles"  -> add to Search criteria
     - "Zscaler-type roles needing 6+ yrs are fine, keep drafting"
     - "PTC was a bad fit, stop drafting MAP-admin roles" -->
```

### Column meanings

- **Decision**: `drafted`, `over-cap`, `unreadable`, or `skipped`.
- **Fit**: 1 (weak) to 5 (strong). This is the order drafts are made in.
- **Posted**: The posting date if shown, otherwise the relative age with the source it came from (for example "~1 day (RR)").
- **Reason**: For skips, the exact rule that triggered. Use one of these: `stale`, `seniority-high`,
  `seniority-low`, `not-remote-us`, `pay<100K`, `in-sheet`, `recent-rejection`, `not-b2b-tech`,
  `off-function`, `staffing/contract`, `closed`. Add a short note when needed.

## How feedback flows back

At the start of each daily run, read the most recent log's **Feedback (Eric)** section and the
`## Learned preferences` section of `CLAUDE.md`. When feedback states a durable rule, add it to
`## Learned preferences` in `CLAUDE.md` in the same commit as that day's log, quoting the date.
