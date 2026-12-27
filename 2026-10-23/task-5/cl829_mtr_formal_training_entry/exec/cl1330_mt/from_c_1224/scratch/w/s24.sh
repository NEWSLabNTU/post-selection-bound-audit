# Usage: s24.sh <folder with code/ and rehearsal/> <output folder> <case>...   the cases one after another
S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"; V="$S/run41/v2"; O=$1; T=$2; shift 2
export PYTHONPATH="$Q/../first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
for k in "$@"; do "$P" -B -s -X utf8 "$Q/records/state24.py" "$O" "$V/varied_ppp/parts.json" "$V" $k > "$T/state24_$k.txt" 2>&1; echo "$k exit $? | $(tail -1 "$T/state24_$k.txt" | cut -c1-120)"; done
