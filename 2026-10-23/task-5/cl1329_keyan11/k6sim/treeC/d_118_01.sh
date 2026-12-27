# 118, own folder, synthetic only: assemble timing tree D from tree C (three files), run the
# byte comparisons, run the 300-window probe and compare its result cells with the tree B and
# tree C probes. Only when the test passes and the cells are identical, start the full-size
# tree D timing alone in tmux.
set -o pipefail
cd /home/thsxw/k11_k6sim
test ! -e treeD
test ! -e runs/D_full_01.jsonl
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is still running"; exit 3; }
cp -r treeC treeD
DEV=treeD/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
cp d_cl240_core.py $DEV/cl298/cl240_core.py
cp d_draws.py $DEV/womdr/draws.py
cp d_refit19.py treeD/k6r3/refit19.py
sha256sum $DEV/cl298/cl240_core.py $DEV/cl298/menu28.so $DEV/womdr/draws.py treeD/k6r3/refit19.py
diff -rq treeC treeD || true
PY=/home/thsxw/cl820/venv/bin/python
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T=0
$PY -I -B test_adeD.py treeD || T=$?
echo "test exit $T"
$PY -I -B mkprobe.py treeD probeD 300 54100 160
$PY -I -B k6synth_01.py probeD runs/probeD_01.jsonl 300 160 1280 2100 46 2>&1 | grep -E '"event": "(group|memory|end)"|Traceback|Error' | cut -c1-2600
echo "probe exit ${PIPESTATUS[0]}"
grep '"event": "stage"' runs/probeD_01.jsonl | sed -E 's/, "status": \{[^}]*\}//; s/"at_s": [0-9.e+-]+, "cpu_s": [0-9.e+-]+, "event": "stage", //' | grep -vE '"inside": \{\}' | cut -c1-900
for f in probeB_02 probeC_01 probeD_01; do echo "$f cells $(grep -c '"cells"' runs/$f.jsonl) $(grep '"cells"' runs/$f.jsonl | sha256sum)"; done
A=$(grep '"cells"' runs/probeC_01.jsonl | sha256sum)
B=$(grep '"cells"' runs/probeD_01.jsonl | sha256sum)
N=$(grep -c '"cells"' runs/probeD_01.jsonl)
if test "$T" = 0 && test "$A" = "$B" && test "$N" -gt 0; then
  grep MemAvailable /proc/meminfo
  cat /proc/loadavg
  tmux new-session -d -s k11_k6D_01 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runD01.sh"
  sleep 12
  tmux list-panes -t k11_k6D_01 -F 'pane #{pane_pid} dead=#{pane_dead}'
  pgrep -u "$(id -u)" -af 'k6synth_01.py treeD' || echo "no process"
  head -c 400 runs/D_full_01.term
  echo
else
  echo "NOT STARTED: test $T, cells equal? [$A] [$B] n=$N"
fi
date +%Y-%m-%dT%H:%M:%S%z
