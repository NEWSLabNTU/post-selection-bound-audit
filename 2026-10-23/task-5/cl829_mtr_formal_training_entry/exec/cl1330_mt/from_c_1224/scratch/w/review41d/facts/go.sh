# Usage: go.sh <c|n> <case> [...]   one case after the other, outputs in out/
F="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review41d/facts"
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p "$F/out"; which="$1"; shift
for k in "$@"; do timeout 500 "$P" -B -s -X utf8 "$F/trial.py" "$F/$which" "$F/base" "$k" > "$F/out/$which.$k.txt" 2>&1; echo "$k rc $?"; cat "$F/out/$which.$k.txt"; done
