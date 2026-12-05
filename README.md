# Eric Haney — Resume & Cover Letters

Version-controlled resume and job-specific applications. Markdown is the source of truth; PDFs are built from it.

## Layout

```
resume/base.md            Master resume (edit this for changes that apply everywhere)
templates/style.css       PDF styling for resume and letters
templates/cover-letter.md Cover-letter voice/structure reference
applications/_template/   Copy this for each new job
applications/<company-role>/
    posting.md            Job description + tailoring notes + status
    resume.md             Tailored resume (starts as a copy of base.md)
    cover-letter.md       Custom cover letter
    *.pdf                 The exact files submitted
scripts/build.sh          Markdown -> PDF (needs pandoc + wkhtmltopdf)
```

## Workflow

1. `cp -r applications/_template applications/acme-revops-manager` and paste the posting into `posting.md`.
2. `cp resume/base.md applications/acme-revops-manager/resume.md`, then tailor it.
3. Write `cover-letter.md`.
4. `scripts/build.sh applications/acme-revops-manager`
5. Commit on a branch per application, e.g. `app/acme-revops-manager`, so `git diff main` shows exactly what was tailored.

Tag submitted versions: `git tag applied/acme-revops-manager`.
