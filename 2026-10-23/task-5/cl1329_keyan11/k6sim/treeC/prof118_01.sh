# 118, own folder, synthetic only: function profile of the 300-window probe under tree D.
# Shares only; a profiled run is slower than a plain one. Runs after the full-size timing ended.
set -o pipefail
cd /home/thsxw/k11_k6sim
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is still running"; exit 3; }
test ! -e runs/probeD_prof.jsonl
PY=/home/thsxw/cl820/venv/bin/python
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
$PY -I -B -m cProfile -o runs/probeD_prof.pstats k6synth_01.py probeD runs/probeD_prof.jsonl 300 160 1280 2100 46 2>&1 | grep -E '"event": "(group|end)"|Traceback|Error' | cut -c1-400
echo "probe exit ${PIPESTATUS[0]}"
echo "cells $(grep '"cells"' runs/probeD_prof.jsonl | sha256sum)"
$PY -I -B pstats_top.py runs/probeD_prof.pstats 45 | cut -c1-170
date +%Y-%m-%dT%H:%M:%S%z
