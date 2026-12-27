S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; M="$S/review26/c_break"; N=$1
export PYTHONPATH="$M/pkg/code;D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
mkdir -p "$M/gen$N"; cd "$M/gen$N"
for w in shared 20261006 20261007 20261008; do "$P" -B -s -X utf8 "$M/pkg/rehearsal/generated41.py" prepare "$M/gen$N/set" $N $w; "$P" -B -s -X utf8 "$M/pkg/rehearsal/generated41.py" seal "$M/gen$N/set" $N $w 1; done
echo "{\"n\": $N, \"root\": \"$M/gen$N/set\"}" > "$M/gen$N/generated.json"; ls "$M/gen$N/set"; date
