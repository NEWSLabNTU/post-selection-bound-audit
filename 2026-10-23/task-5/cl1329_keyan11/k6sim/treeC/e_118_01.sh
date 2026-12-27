# 118, own folder, synthetic only: assemble timing tree E from tree D (one file), run the byte
# comparison of the stacked forms, run the 300-window probe and compare its result cells with
# the earlier probes. Starts nothing else.
set -o pipefail
cd /home/thsxw/k11_k6sim
test ! -e treeE
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is still running"; exit 3; }
cp -r treeD treeE
cp e_reader_r2.py treeE/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py
sha256sum treeE/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py
diff -rq treeD treeE || true
PY=/home/thsxw/cl820/venv/bin/python
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T=0
$PY -I -B test_prepE.py || T=$?
echo "test exit $T"
$PY -I -B mkprobe.py treeE probeE 300 54100 160
$PY -I -B k6synth_01.py probeE runs/probeE_01.jsonl 300 160 1280 2100 46 2>&1 | grep -E '"event": "(group|end)"|Traceback|Error' | cut -c1-1500
echo "probe exit ${PIPESTATUS[0]}"
grep '"event": "stage"' runs/probeE_01.jsonl | sed -E 's/, "status": \{[^}]*\}//; s/"at_s": [0-9.e+-]+, "cpu_s": [0-9.e+-]+, "event": "stage", //' | grep -vE '"inside": \{\}' | head -n 2 | cut -c1-900
for f in probeB_02 probeC_01 probeD_01 probeE_01; do echo "$f cells $(grep -c '"cells"' runs/$f.jsonl) $(grep '"cells"' runs/$f.jsonl | sha256sum)"; done
cat /proc/loadavg
date +%Y-%m-%dT%H:%M:%S%z
