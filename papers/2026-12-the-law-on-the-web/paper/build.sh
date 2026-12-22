#!/bin/sh
# Builds main.pdf with LuaLaTeX and BibTeX. Auxiliary files go to a temporary folder.
cd "$(dirname "$0")" || exit 1
AUX="${TMPDIR:-/tmp}/weblaw_paper_aux"
mkdir -p "$AUX/sections"
latexmk -lualatex -interaction=nonstopmode -halt-on-error -auxdir="$AUX" -outdir=. main.tex > "$AUX/latexmk.txt" 2>&1
status=$?
grep -E '^!|^l\.[0-9]+ ' "$AUX/main.log" | head -20
grep -E 'Warning|undefined|multiply' "$AUX/main.log" | grep -v -E 'unicode-math|Font shape|size substitution|rerunfilecheck|Rerun' | sort | uniq -c | head -40
grep -E '^(Over|Under)full .hbox' "$AUX/main.log" | sort | uniq -c | sort -rn | head -40
grep -E '^Output written' "$AUX/main.log"
exit $status
