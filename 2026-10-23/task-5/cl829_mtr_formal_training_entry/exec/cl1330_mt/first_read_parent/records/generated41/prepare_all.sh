#!/usr/bin/bash
# all three seeds of the full set, two processes, by the module's own command line
Q=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent
PY=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=$Q/code
R=$Q/records/generated41/set5858
for s in 20261006 20261007 20261008; do
  $PY -B -X utf8 $Q/rehearsal/generated41.py prepare $R 5858 $s 0 2 & a=$!
  $PY -B -X utf8 $Q/rehearsal/generated41.py prepare $R 5858 $s 1 2 & b=$!
  wait $a; ra=$?; wait $b; rb=$?
  echo "seed $s parts rc $ra $rb"
  $PY -B -X utf8 $Q/rehearsal/generated41.py seal $R 5858 $s 2; echo "seal rc $?"
done
