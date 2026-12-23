#!/bin/sh
# Builds main.pdf with LuaLaTeX and BibTeX. Auxiliary files go to a temporary folder.
cd "$(dirname "$0")" || exit 1
if ! command -v lualatex >/dev/null 2>&1 && [ -d "$HOME/Library/TinyTeX/bin/universal-darwin" ]; then
  export PATH="$PATH:$HOME/Library/TinyTeX/bin/universal-darwin"
fi
AUX="${TMPDIR:-/tmp}/counts_paper_aux"
mkdir -p "$AUX"
latexmk -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -auxdir="$AUX" -outdir="$AUX" main.tex > "$AUX/latexmk.txt" 2>&1
status=$?
grep -E '^!|^[^ ]*:[0-9]+:' "$AUX/main.log" | head -20
grep -E 'Warning|undefined|multiply' "$AUX/main.log" | grep -v -E 'unicode-math|Font shape|size substitution|rerunfilecheck|Rerun' | sort | uniq -c | head -40
grep -E '^(Over|Under)full .hbox' "$AUX/main.log" | sort | uniq -c | sort -rn | head -40
grep -E '^Output written' "$AUX/main.log"
if [ "$status" -eq 0 ]; then cp "$AUX/main.pdf" main.pdf && cp "$AUX/main.bbl" main.bbl; fi
exit $status
