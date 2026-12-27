S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; M="$S/review26/c_break"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
timeout 580 "$P" -B -s -X utf8 "$M/pkg/rehearsal/run41.py" "$M/gen300" $1 > "$M/big_$1.txt" 2>&1; echo "exit $?" >> "$M/big_$1.txt"
