#!/usr/bin/env bash
# Rebuild cover_letter_jcim.pdf (one page) and jcim_checklist.pdf from their Markdown sources.
# Needs pandoc and a TeX engine; set TECTONIC to the tectonic executable if it is not on PATH.
set -euo pipefail
cd "$(dirname "$0")"
ENGINE="${TECTONIC:-tectonic}"
pandoc cover_letter_jcim.md -o cover_letter_jcim.pdf --pdf-engine="$ENGINE" \
  -V geometry:"top=1.4cm,bottom=1.4cm,left=1.9cm,right=1.9cm" -V fontsize=11pt -V mainfont="Times New Roman" \
  -V pagestyle=empty -V linestretch=0.93
# the checklist's ballot boxes are typeset with amssymb
tmp="$(mktemp -d)"
python - "$tmp/chk.md" <<'EOF'
import sys
b = chr(92)
s = open("jcim_checklist.md", encoding="utf-8").read()
s = s.replace("☒", "$" + b + "boxtimes$").replace("☐", "$" + b + "square$")
open(sys.argv[1], "w", encoding="utf-8").write(s)
EOF
pandoc "$tmp/chk.md" -o jcim_checklist.pdf --pdf-engine="$ENGINE" -V geometry:"margin=2cm" -V papersize=letter \
  -V fontsize=11pt -V mainfont="Times New Roman" -V header-includes="$(printf '%susepackage{amssymb}' '\')"
rm -rf "$tmp"
python -c "import fitz; print('cover letter pages', len(fitz.open('cover_letter_jcim.pdf')), '| checklist pages', len(fitz.open('jcim_checklist.pdf')))"
