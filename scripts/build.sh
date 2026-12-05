#!/usr/bin/env bash
# Build PDFs from Markdown.
#   scripts/build.sh                      -> builds resume/base.md
#   scripts/build.sh applications/<slug>  -> builds resume.md + cover-letter.md in that folder
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CSS="$ROOT/templates/style.css"

render() {  # $1 = input .md, $2 = output .pdf, $3 = extra body class (optional)
  local tmp; tmp="$(mktemp --suffix=.html)"
  pandoc "$1" -f markdown -t html5 --standalone --metadata title=" " \
    --css "$CSS" --embed-resources -o "$tmp"
  [ -n "${3:-}" ] && sed -i "s/<body>/<body class=\"$3\">/" "$tmp"
  sed -i 's#<header id="title-block-header">.*</header>##' "$tmp"
  wkhtmltopdf -q --enable-local-file-access -s Letter \
    -T 0.5in -B 0.5in -L 0.6in -R 0.6in "$tmp" "$2"
  rm -f "$tmp"
  echo "built $2"
}

if [ $# -eq 0 ]; then
  render "$ROOT/resume/base.md" "$ROOT/resume/Eric_Haney_Resume.pdf"
else
  DIR="$ROOT/$1"
  [ -f "$DIR/resume.md" ] && render "$DIR/resume.md" "$DIR/Eric_Haney_Resume.pdf"
  [ -f "$DIR/cover-letter.md" ] && render "$DIR/cover-letter.md" "$DIR/Eric_Haney_Cover_Letter.pdf" letter
fi
