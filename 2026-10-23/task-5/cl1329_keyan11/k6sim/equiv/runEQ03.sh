#!/bin/bash
# Runs inside tmux on 118, one CPU process at a time, 300-window synthetic probe world.
# Part 1: for trees E, B, A the last stream of the plan (index 100 to 106: the j=0 rows with the
#         directed acceptance group), output runs/eq3_<X>_01.jsonl.
# Part 2: all 107 groups with the diagnosis, tree E and then tree A, output runs/eq4_<X>_01.jsonl.
cd /home/thsxw/k11_k6sim
run() {
  env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    /home/thsxw/cl820/venv/bin/python -I -B k6groups_03.py probe$1 runs/$2.jsonl 300 160 1280 2100 $3 2>&1 | tee runs/$2.term
  echo "EXIT ${PIPESTATUS[0]} $(date +%Y-%m-%dT%H:%M:%S%z)" | tee -a runs/$2.term
}
for t in E B A; do run $t eq3_${t}_01 100; done
echo "PART1 DONE $(date +%Y-%m-%dT%H:%M:%S%z)" | tee runs/eq3_part1.done
for t in E A; do run $t eq4_${t}_01; done
echo "PART2 DONE $(date +%Y-%m-%dT%H:%M:%S%z)" | tee runs/eq4_part2.done
sleep 86400
