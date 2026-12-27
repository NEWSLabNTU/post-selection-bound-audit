"""Launcher of the K7 cause test on 118: deploys two files beside the running test and starts after that test has ended.  usage: python -B tools/make_run_k7.py"""
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent.parent
PLAN = '97323d5dcfd24ab587fbda77f16a804bbb846f0c968d0aa5a4d6ccbf435bba10'
sha = lambda b: hashlib.sha256(b).hexdigest()
if sha((H / 'PLAN_DIAG_FLOAT64_K7.md').read_bytes()) != PLAN:
    raise SystemExit('plan digest')
prog = (H / 'tools/diag_float64_originals.py').read_bytes()
run = r'''E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
J=$P/jobs/checks_gpu1
N=0
until grep -q DIAG64_ALL_END $P/diag_64b/RUN.log; do N=$((N+1)); if [ $N -gt 180 ]; then echo WAIT_TOO_LONG; exit 1; fi; sleep 30; done
sleep 10
date -Is
SHA=$(awk '$1=="gpu1_originals_s06"{print $2}' $J/ORDER.txt)
env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_float64_originals.py $J/gpu1_originals_s06.json $SHA DIAG64_K7.json 60 2>&1 | tail -n 14
echo "JUDGE K7"
$PY -B judge_float64_r2.py DIAG64_K7.json --selftest
date -Is
echo K7_ALL_END
'''.encode()
old = (H / 'remote/run_diag64_r4.sh').read_text(encoding='utf-8')
env = [x for x in old.splitlines() if 'CUBLAS_WORKSPACE_CONFIG' in x]
if len(env) != 1 or env[0].split('CUDA_VISIBLE_DEVICES')[0].strip() not in run.decode():
    raise SystemExit('environment differs from the running test: %r' % env)
out = ['nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader', 'set -eu', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'date -Is', 'test -d $P/diag_64b', 'mkdir $P/diag_64k7', 'cd $P/diag_64k7',
       'cp $P/diag_64b/diag_map_selection_r2.py $P/diag_64b/diag_float64_r3.py $P/diag_64b/judge_float64_r2.py .',
       "echo '8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9  diag_float64_r3.py' | sha256sum -c", "echo '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  judge_float64_r2.py' | sha256sum -c"]
for name, b in (('diag_float64_originals.py', prog), ('run.sh', run)):
    out += ["cat > %s <<'EOF_%s'" % (name, name[:4]), b.decode('utf-8').rstrip('\n'), 'EOF_' + name[:4], "echo '%s  %s' | sha256sum -c" % (sha(b), name)]
out += ['setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &', 'echo "PID $!"', 'sleep 3', 'cat RUN.log', 'echo START_DONE', '']
t = H / 'remote/run_diag64_k7.sh'
with open(t, 'xb') as f:
    f.write('\n'.join(out).encode('utf-8'))
print(sha(t.read_bytes()), t.name)
