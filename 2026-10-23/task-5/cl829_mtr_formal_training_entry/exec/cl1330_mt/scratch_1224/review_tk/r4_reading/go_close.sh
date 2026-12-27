E=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt
M=$E/scratch_1224/review_tk/r4_reading
export PYTHONPATH=$E/first_read_fields OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 TEMP=$M/tmp TMP=$M/tmp
C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe -B -s -X utf8 $M/probe.py $M close > $M/probe_close3.txt 2>&1
echo rc $? >> $M/probe_close3.txt
