#!/bin/sh
# Builds main.pdf with LuaLaTeX and BibTeX. Auxiliary files go to a temporary folder of this paper alone.
cd "$(dirname "$0")" || exit 1
AUX="${TMPDIR:-/tmp}/aperture_binding_paper_aux"
mkdir -p "$AUX/sections"
latexmk -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -auxdir="$AUX" -outdir="$AUX" main.tex > "$AUX/latexmk.txt" 2>&1
status=$?
grep -E '^!|^[^ ]*:[0-9]+:' "$AUX/main.log" | head -20
grep -E 'Warning|undefined|multiply' "$AUX/main.log" | grep -v -E 'unicode-math|Font shape|size substitution|rerunfilecheck|Rerun' | sort | uniq -c | head -40
grep -E '^(Over|Under)full .hbox' "$AUX/main.log" | sort | uniq -c | sort -rn | head -40
grep -E '^Output written' "$AUX/main.log"
if [ "$status" -eq 0 ]; then cp "$AUX/main.pdf" main.pdf; [ -f "$AUX/main.bbl" ] && cp "$AUX/main.bbl" main.bbl; fi
exit $status
