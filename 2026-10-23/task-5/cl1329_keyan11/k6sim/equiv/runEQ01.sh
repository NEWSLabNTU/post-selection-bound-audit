#!/bin/bash
# Runs inside tmux on 118. For each tree letter given, one after another: all 107 groups on the
# 300-window synthetic probe world. Output stays on the terminal and is copied to runs/eq_<X>_01.term.
cd /home/thsxw/k11_k6sim
for t in "$@"; do
  env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    /home/thsxw/cl820/venv/bin/python -I -B k6groups_01.py probe$t runs/eq_${t}_01.jsonl 300 160 1280 2100 2>&1 | tee runs/eq_${t}_01.term
  echo "EXIT ${PIPESTATUS[0]} $(date +%Y-%m-%dT%H:%M:%S%z)" | tee -a runs/eq_${t}_01.term
done
sleep 86400
