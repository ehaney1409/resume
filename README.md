# Eric Haney — Resume & Cover Letters

Version-controlled resume and job-specific applications. Markdown is the source of truth; PDFs are built from it.

## Layout

```
resume/base.md            Master resume (edit this for changes that apply everywhere)
templates/style.css       PDF styling for resume and letters
templates/google-docs/    Word exports of the live Google Docs (the format masters)
templates/cover-letter-sample.md  Reference letter (6sense) in the input format
templates/cover-letter-style.md   Voice and structure notes
applications/_template/   Copy this for each new job
applications/<company-role>/
    posting.md            Job description + tailoring notes + status
    resume.md             Tailored resume (starts as a copy of base.md)
    cover-letter.md       Custom cover letter
    *.pdf                 The exact files submitted
scripts/make_docx.py      Markdown -> .docx in the Google Docs format (python-docx)
scripts/build.sh          Markdown -> quick PDF preview (pandoc + wkhtmltopdf)
```

## Workflow

1. `cp -r applications/_template applications/acme-revops-manager` and paste the posting into `posting.md`.
2. `cp resume/base.md applications/acme-revops-manager/resume.md`, then tailor it.
3. Write `cover-letter.md`.
4. `scripts/build.sh applications/acme-revops-manager`
5. Commit on a branch per application, e.g. `app/acme-revops-manager`, so `git diff main` shows exactly what was tailored.

Tag submitted versions: `git tag applied/acme-revops-manager`.

## Google Docs format

The `.docx` masters in `templates/google-docs/` are exports of the Google Docs
"Eric Haney Resume - 12/05/2026" and "Eric Haney Cover Letter - 1/25/2026".
`make_docx.py` fills them with the Markdown text, so fonts, spacing, tab-aligned
headers and bullets stay identical. The output is uploaded to Google Drive
(folder "Job Applications (from GitHub)") and converted into a Google Doc.

```
python3 scripts/make_docx.py resume       applications/<slug>/resume.md       out.docx
python3 scripts/make_docx.py cover-letter applications/<slug>/cover-letter.md out.docx
```

Resume rules: keep one bullet list per role plus Additional Information (7 lists).
Company names, titles, dates and education come from the master. If those change,
edit the Google Doc and re-export it to `templates/google-docs/resume-master.docx`.

Cover letter front matter needs `role`, `date`, and optionally `salutation`.
Everything after it becomes the body, one paragraph per blank-line block.
