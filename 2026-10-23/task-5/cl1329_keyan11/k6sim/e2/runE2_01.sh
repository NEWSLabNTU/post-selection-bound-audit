#!/bin/bash
# Runs inside tmux on 118, one CPU process at a time, synthetic only.
# Waits for the continuous tree A sweep of runEQ03.sh, then for the revised tree E (treeE2 =
# tree E with k6r3/refit19.py of tree A):
#   1 refit distance test, 2 one-sided fault runs (300-window probe world, one group each),
#   3 full-size timing of one zero-dose group, 4 all 107 groups with the diagnosis.
cd /home/thsxw/k11_k6sim
while test ! -e runs/eq4_part2.done && pgrep -u "$(id -u)" -f 'k6groups_03.py' >/dev/null; do sleep 20; done
PY=/home/thsxw/cl820/venv/bin/python
run() {   # run <output stem> <script> <args...>
  local stem=$1; shift
  env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    $PY -I -B "$@" 2>&1 | tee runs/$stem.term
  echo "EXIT ${PIPESTATUS[0]} $(date +%Y-%m-%dT%H:%M:%S%z)" | tee -a runs/$stem.term
}
echo "START $(date +%Y-%m-%dT%H:%M:%S%z) $(cat /proc/loadavg)" | tee runs/e2_start.txt
run e2_menu_01 test_menuE2.py treeE2
run flt_E2_none_01  k6fault_01.py probeE2 runs/flt_E2_none_01.jsonl  300 160 1280 2100 none
run flt_E2_main_01  k6fault_01.py probeE2 runs/flt_E2_main_01.jsonl  300 160 1280 2100 main
run flt_E2_refit_01 k6fault_01.py probeE2 runs/flt_E2_refit_01.jsonl 300 160 1280 2100 refit
run flt_E_main_01   k6fault_01.py probeE  runs/flt_E_main_01.jsonl   300 160 1280 2100 main
echo "FAULTS DONE $(date +%Y-%m-%dT%H:%M:%S%z)" | tee runs/e2_faults.done
run E2_full_01 k6synth_01.py treeE2 runs/E2_full_01.jsonl 5858 3247 97218 39162 46
echo "TIMING DONE $(date +%Y-%m-%dT%H:%M:%S%z)" | tee runs/e2_timing.done
run eq4_E2_01 k6groups_03.py probeE2 runs/eq4_E2_01.jsonl 300 160 1280 2100
echo "ALL DONE $(date +%Y-%m-%dT%H:%M:%S%z)" | tee runs/e2_all.done
sleep 86400
