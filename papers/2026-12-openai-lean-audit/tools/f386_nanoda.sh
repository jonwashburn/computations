#!/bin/sh
# Runs INSIDE the sandbox: check one export with nanoda (an independent checker written in Rust).
# Any axiom outside the three standard ones is an error, whether or not a theorem uses it.
# Usage: f386_nanoda.sh <label> [threads] [stack bytes per thread]
D=/work/second; l=$1; t=${2:-8}; s=${3:-1073741824}
cat > "$D/$l.config.json" <<J
{"export_file_path": "$D/$l.ndjson", "use_stdin": false, "num_threads": $t, "stack_size_bytes": $s,
 "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"], "unpermitted_axiom_hard_error": true,
 "nat_extension": true, "string_extension": true, "print_success_message": true}
J
ulimit -s unlimited 2>/dev/null || ulimit -s "$(ulimit -H -s)"
a=$(date +%s); "$D/bin/nanoda_bin" "$D/$l.config.json" > "$D/$l.nanoda.log" 2>&1; c=$?; b=$(date +%s)
echo "nanoda $l exit=$c seconds=$((b-a)) threads=$t $(tail -c 500 "$D/$l.nanoda.log" | tr '\n' ' ')" | tee "$D/$l.nanoda.txt"
