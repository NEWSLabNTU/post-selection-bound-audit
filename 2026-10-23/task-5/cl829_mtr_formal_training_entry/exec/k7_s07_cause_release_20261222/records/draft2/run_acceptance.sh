# Runs ACCEPTANCE_K7CAUSE07_PC.md on the PC.  usage: run_acceptance.sh LAUNCH.sh NEW_SCRATCH_ROOT OUT_DIR   (Git Bash, no server)
set -u
HERE=$(cd "$(dirname "$0")" && pwd); LAUNCH=$1; ROOT=$2; OUT=$3
PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe
export PYTHONIOENCODING=utf-8
mkdir -p "$ROOT/lr" "$OUT"
W=$(cygpath -m "$ROOT")
sha256sum "$HERE"/*.md "$HERE"/*.py "$HERE"/*.sh "$HERE"/../tools/* "$HERE"/../remote/read_k7cause07.sh "$LAUNCH" | sed 's#  .*/#  #' > "$OUT/inputs.sha256"
"$PY" -B "$HERE/toy_site.py" "$W/toy" make > "$OUT/make.txt" 2>&1 || { cat "$OUT/make.txt"; exit 1; }
run() { c=$1; shift; for s in "$@"; do timeout 280 "$PY" -B "$HERE/toy_site.py" "$W/toy" $s $c > "$OUT/${c}_$s.txt" 2>&1; done; }
run plain main control report && run again main && true &
for c in header identity flags memory order; do run $c main & done
run nohook control & run wait control &
for c in weights leak kernel; do run $c main control report & done
"$BASH" "$HERE/launch_rehearsal.sh" "$LAUNCH" "$HERE/../remote/read_k7cause07.sh" "$ROOT/lr" > "$OUT/launch.txt" 2>&1 &
wait
"$PY" -B "$HERE/judge_acceptance.py" "$OUT"
