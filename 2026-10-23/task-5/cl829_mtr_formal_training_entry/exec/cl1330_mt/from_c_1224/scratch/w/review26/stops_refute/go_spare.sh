export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
B="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review26/stops_refute"
timeout 100 "$P" -B -s -X utf8 "$B/go_spare.py" "$@" 2>&1
