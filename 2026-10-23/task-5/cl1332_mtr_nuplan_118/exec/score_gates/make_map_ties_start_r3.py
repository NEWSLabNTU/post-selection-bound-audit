import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
text = lambda n: (HERE / n).read_text(encoding='utf-8')
body, gate = text('map_ties_r3.py'), text('gate_evidence_mtr.py')
d = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
s = '''nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free, CPU only: count of the map ties in the MTR development inputs, all 2,915 windows
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
W=$G/map_ties_r3
I=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
test ! -e $W
mkdir $W
cd $W
cat > map_ties.py <<'EOF_T'
%sEOF_T
cp $G/gate_evidence_mtr.py .
echo "%s  map_ties.py" | sha256sum -c --quiet && echo "%s  gate_evidence_mtr.py" | sha256sum -c --quiet && echo PACKAGE_OK
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$PY -B map_ties.py selftest | tail -n 1
setsid nohup nice -n 19 $PY -B map_ties.py run --windows $I/WINDOWS.jsonl --windows-sha 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 --inputs $I/windows --orders $G/B10_ORDERS.json \\
  --orders-sha f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6 --geo-digest 0b95b39f9e753f0ea2e3fb1941a5120da8beafc65cd24ab5cebbb7f1927db034 --out $W/out --workers 8 > run.out 2> run.err < /dev/null &
echo "RUN_PID $!"
sleep 25
tail -n 2 run.out; tail -n 3 run.err
echo START_END
''' % (body, d(body), d(gate))
out = HERE / 'remote/START_MAP_TIES_r3.sh'
out.open('x', encoding='utf-8', newline='\n').write(s)
print(d(s), out.name)
print(d(body), 'map_ties_r3.py')
print(d(text('ACCEPTANCE_PLAN_MAP_TIES_r2.md')), 'ACCEPTANCE_PLAN_MAP_TIES_r2.md')
