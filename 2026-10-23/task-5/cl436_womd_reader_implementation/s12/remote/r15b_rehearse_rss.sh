nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=$R/dev_33; TS=$R/tests_s12_rss; T=$R/t33rss_large600
REF=$R/t33/runs/large600
for p in $TS $T; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
for p in $REF/config.json $REF/run/seed/20261006/ARM_GAINS.csv; do test -f $p || { echo "STOP: absent $p"; exit 3; }; done
mkdir $TS $T || exit 3
cat > $TS/m_rss12.py <<'CL436_RSS_PROBE_41C7'
"""CL436, CL536 point 4: resident memory at every check point of the frozen arms core. Out of the package; stand-in only.

  python -B m_rss12.py --out FILE [--skip-noise-run] -- <womdr.entry arguments>     started in the package root

cl298_core.rss_check is wrapped in memory: the wrapper writes one line (source line of the caller, label, VmRSS, VmHWM,
time) and then calls the unchanged function, which still compares with 12 GiB and still raises. The record is written
before that call, so a reading that raises is recorded too. No file of the package changes.
--skip-noise-run: the noise hook still prepares (so the memory held when arms starts is the same) but does not run. It
follows arms, so nothing up to the last check point depends on it.
"""
import json
import os
import sys
import time

args = sys.argv[1:sys.argv.index('--')]
rest = sys.argv[sys.argv.index('--') + 1:]
OUT = args[args.index('--out') + 1]
SKIP_NOISE = '--skip-noise-run' in args
sys.path[0] = os.getcwd()                                 # the package root, as `python -m womdr.entry`
if rest[rest.index('--mode') + 1] != 'standin':
    raise SystemExit('stand-in only')
out = open(OUT, 'x', encoding='utf-8', buffering=1)


def record(event, **kw):
    rec = dict(kw, event=event, t=time.time())
    with open('/proc/self/status', encoding='ascii', errors='replace') as f:
        for line in f:
            if line.startswith('VmRSS:'):
                rec['rss_kb'] = int(line.split()[1])
            elif line.startswith('VmHWM:'):
                rec['hwm_kb'] = int(line.split()[1])
    out.write(json.dumps(rec, sort_keys=True) + '\n')


from womdr import arms, noise                             # noqa: E402

plain_run = arms.ArmsHook.run


def arms_run(self, ctx):
    import cl298_core as X
    real = X.rss_check

    def check(where, chk):
        caller = sys._getframe(1)
        record('check', line=caller.f_lineno, file=os.path.basename(caller.f_code.co_filename), where=where,
               limit_kb=int(X.RSS_LIMIT_GB * 1048576))
        del caller
        return real(where, chk)

    X.rss_check = check
    record('arms_begin')
    try:
        return plain_run(self, ctx)
    finally:
        record('arms_end')
        X.rss_check = real


def noise_not_run(self, ctx):
    ctx['aggregates']['noise'] = {'input_status': 'memory probe: not run'}


arms.ArmsHook.run = arms_run
if SKIP_NOISE:
    noise.NoiseHook.run = noise_not_run
from womdr import entry                                   # noqa: E402

rc = entry.main(rest)
record('process_end', rc=rc)
out.close()
sys.exit(rc)
CL436_RSS_PROBE_41C7
echo "470ef5b4d52bf0457c821ff74c857a61c37aa3daf08c50e8d5704fb2a2ecb90b  $TS/m_rss12.py" | sha256sum -c - || { echo "STOP: digest m_rss12.py"; exit 4; }
cat > $TS/m_rss12_compare.py <<'CL436_RSS_PROBE_41C7'
"""CL436, CL536 point 4: the arms block of two SEED_AGGREGATES files of stand-in runs, compared whole.

  python -I -B m_rss12_compare.py REFERENCE PROBE      prints the replaceable count and whether the blocks are equal
"""
import json
import sys

blocks = []
for path in sys.argv[1:3]:
    with open(path, encoding='utf-8') as f:
        blocks.append(json.load(f)['arms'])
print('replaceable %d' % blocks[1]['replaceable'])
print('arms aggregates equal' if blocks[0] == blocks[1] else 'arms aggregates differ')
CL436_RSS_PROBE_41C7
echo "ed2fbded6c2c553f2cc319d8560158deea3c22dd3be8877431aa74acebec7a36  $TS/m_rss12_compare.py" | sha256sum -c - || { echo "STOP: digest m_rss12_compare.py"; exit 4; }
echo "== reference configuration"
sha256sum $REF/config.json
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
cd $D || exit 3
echo "== start $(date -Ins)"
echo "command: nice -n 19 ionice -c2 -n7 $PY -B $TS/m_rss12.py --out $T/rss.jsonl --skip-noise-run -- --config $REF/config.json --mode standin --root $T/run seed 20261006"
nice -n 19 ionice -c2 -n7 $PY -B $TS/m_rss12.py --out $T/rss.jsonl --skip-noise-run -- --config $REF/config.json --mode standin --root $T/run seed 20261006 < /dev/null
echo "probe rc $?"
echo "== end of probe $(date -Ins)"
echo "== readings"
test -f $T/rss.jsonl && cat $T/rss.jsonl
echo "== products against the run without the probe"
for f in ARM_GAINS.csv PROJECTION_SIGN.json; do sha256sum $REF/run/seed/20261006/$f $T/run/seed/20261006/$f; done
$PY -I -B $TS/m_rss12_compare.py $REF/run/seed/20261006/SEED_AGGREGATES.json $T/run/seed/20261006/SEED_AGGREGATES.json
echo "== end"
