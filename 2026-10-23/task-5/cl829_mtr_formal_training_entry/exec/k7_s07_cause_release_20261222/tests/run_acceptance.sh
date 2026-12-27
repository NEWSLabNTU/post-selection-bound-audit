# Runs ACCEPTANCE_K7CAUSE07_PC.md on the PC.  usage: run_acceptance.sh LAUNCH.sh NEW_SCRATCH_ROOT NEW_OUT_DIR   (Git Bash, no server)
set -u
HERE=$(cd "$(dirname "$0")" && pwd); LAUNCH=$1; ROOT=$2; OUT=$3
PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe
export PYTHONIOENCODING=utf-8
mkdir "$OUT" && mkdir -p "$ROOT/lr" || exit 1
W=$(cygpath -m "$ROOT")
sha256sum "$HERE"/*.md "$HERE"/*.py "$HERE"/*.sh "$HERE"/../tools/* "$HERE"/../remote/read_k7cause07.sh "$LAUNCH" | sed 's# \*\?/.*/#  #' > "$OUT/inputs.sha256"
"$PY" -B "$HERE/../tools/build_remote.py" "$(cygpath -m "$ROOT")/built.sh" > "$OUT/build.txt" 2>&1 && cmp "$ROOT/built.sh" "$LAUNCH" || { echo "LAUNCH is not the build of these tools"; exit 1; }
"$PY" -B "$HERE/toy_site.py" "$W/toy" make > "$OUT/make.txt" 2> "$OUT/make.err" || { cat "$OUT/make.err"; exit 1; }
run() { c=$1; shift; for s in "$@"; do timeout 280 "$PY" -B "$HERE/toy_site.py" "$W/toy" $s $c >> "$OUT/${c}_$s.txt" 2>> "$OUT/${c}_$s.err"; done; }
(run plain main control report; run again main) &
for c in weights leak kernel partial residual; do run $c main control report & done
run oom main main control control report report &
for c in header identity flags memory unread order lostinput lostshard badshard; do run $c main & done
for c in nohook wait clock; do run $c control & done
wait
"$BASH" "$HERE/launch_rehearsal.sh" "$LAUNCH" "$HERE/../remote/read_k7cause07.sh" "$ROOT/lr" > "$OUT/launch.txt" 2>&1
"$PY" -B "$HERE/judge_acceptance.py" "$OUT"
