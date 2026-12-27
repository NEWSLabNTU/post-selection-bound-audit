#!/bin/bash
# Runs inside tmux on 118. Output stays on the terminal and is copied to runs/D_full_01.term.
cd /home/thsxw/k11_k6sim
env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  /home/thsxw/cl820/venv/bin/python -I -B k6synth_01.py treeD runs/D_full_01.jsonl 5858 3247 97218 39162 46 2>&1 | tee runs/D_full_01.term
echo "EXIT ${PIPESTATUS[0]} $(date +%Y-%m-%dT%H:%M:%S%z)" | tee -a runs/D_full_01.term
sleep 86400
