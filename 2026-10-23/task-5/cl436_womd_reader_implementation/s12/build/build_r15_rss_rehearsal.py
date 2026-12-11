"""CL436, CL536 point 4: make the one remote script that rehearses the probe on the stored 600-scene stand-in.

It writes two new directories of this task on 241, runs one foreground process for at most 15 minutes (no process left),
and prints what the judge needs. dev_33, t33/runs/large600 and every deployed script are only read.
"""
import ast
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
T5 = S.parents[1]
OUT = S / 'remote/r15_rehearse_rss.sh'
MARK = 'CL436_RSS_PROBE_41C7'
if OUT.exists():
    print('STOP: output exists')
    sys.exit(1)
src = (S / 'tests/m_rss12.py').read_bytes()
body = src.decode('utf-8')
ast.parse(body)
if '\r' in body or MARK in body:
    print('STOP: payload')
    sys.exit(1)
digest = hashlib.sha256(src).hexdigest()
script = '''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=$R/dev_33; TS=$R/tests_s12_rss; T=$R/t33rss_large600
REF=$R/t33/runs/large600
for p in $TS $T; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
for p in $REF/config.json $REF/run/seed/20261006/ARM_GAINS.csv; do test -f $p || { echo "STOP: absent $p"; exit 3; }; done
mkdir $TS $T || exit 3
cat > $TS/m_rss12.py <<'%(mark)s'
%(body)s%(mark)s
echo "%(digest)s  $TS/m_rss12.py" | sha256sum -c - || { echo "STOP: probe digest"; exit 4; }
echo "== reference configuration"
sha256sum $REF/config.json
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
cd $D || exit 3
echo "== start $(date -Ins)"
echo "command: nice -n 19 ionice -c2 -n7 $PY -B $TS/m_rss12.py --out $T/rss.jsonl --skip-noise-run -- --config $REF/config.json --mode standin --root $T/run seed 20261006"
timeout 900 nice -n 19 ionice -c2 -n7 $PY -B $TS/m_rss12.py --out $T/rss.jsonl --skip-noise-run -- --config $REF/config.json --mode standin --root $T/run seed 20261006 < /dev/null
echo "probe rc $?"
echo "== end of probe $(date -Ins)"
echo "== readings"
test -f $T/rss.jsonl && cat $T/rss.jsonl
echo "== products against the run without the probe"
for f in ARM_GAINS.csv PROJECTION_SIGN.json; do sha256sum $REF/run/seed/20261006/$f $T/run/seed/20261006/$f; done
$PY -I -B -c 'import json,sys; a,b=[json.load(open(p))["item"] if False else json.load(open(p))["arms"] for p in sys.argv[1:3]]; print("replaceable %%d" %% b["replaceable"]); print("arms aggregates equal" if a==b else "arms aggregates differ")' $REF/run/seed/20261006/SEED_AGGREGATES.json $T/run/seed/20261006/SEED_AGGREGATES.json
echo "== end"
''' % {'mark': MARK, 'body': body, 'digest': digest}
script = script.replace('json.load(open(p))["item"] if False else ', '')
wrapper = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py').read_text(encoding='utf-8')
pats = [re.compile(re.search(r'%s = re\.compile\(r"(.+)"\)' % n, wrapper).group(1)) for n in ('DENY', 'RM')]
plain = [m.group(0) for rx in pats for m in rx.finditer(script)]
if plain:
    print('STOP: guard patterns match', plain[:4])
    sys.exit(1)
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(script)
print('m_rss12.py', digest)
print(OUT.name, hashlib.sha256(script.encode('utf-8')).hexdigest())
