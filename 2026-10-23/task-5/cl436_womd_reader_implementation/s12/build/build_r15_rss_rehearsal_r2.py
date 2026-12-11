"""CL436, CL536 point 4, revision 2 of the builder of the probe's rehearsal script (the first one's output was never sent).

Why: the first script compared two files with inline code (rule 10: checks are saved files) and wrapped the probe in
`timeout`, which would signal a process on expiry. Here the comparison is a deployed file and nothing sends a signal.
The probe, its arguments, the paths and every compared item are unchanged.
"""
import ast
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
T5 = S.parents[1]
OUT = S / 'remote/r15b_rehearse_rss.sh'
MARK = 'CL436_RSS_PROBE_41C7'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not OUT.exists(), 'output exists')
put, sums = '', []
for name in ('m_rss12.py', 'm_rss12_compare.py'):
    src = (S / 'tests' / name).read_bytes()
    body = src.decode('utf-8')
    ast.parse(body)
    need('\r' not in body and MARK not in body and body.endswith('\n'), 'payload ' + name)
    digest = hashlib.sha256(src).hexdigest()
    sums.append('%s %s' % (name, digest))
    put += "cat > $TS/%s <<'%s'\n%s%s\n" % (name, MARK, body, MARK)
    put += 'echo "%s  $TS/%s" | sha256sum -c - || { echo "STOP: digest %s"; exit 4; }\n' % (digest, name, name)
script = '''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=$R/dev_33; TS=$R/tests_s12_rss; T=$R/t33rss_large600
REF=$R/t33/runs/large600
for p in $TS $T; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
for p in $REF/config.json $REF/run/seed/20261006/ARM_GAINS.csv; do test -f $p || { echo "STOP: absent $p"; exit 3; }; done
mkdir $TS $T || exit 3
''' + put + '''echo "== reference configuration"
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
'''
wrapper = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py').read_text(encoding='utf-8')
pats = [re.compile(re.search(r'%s = re\.compile\(r"(.+)"\)' % n, wrapper).group(1)) for n in ('DENY', 'RM')]
plain = [m.group(0) for rx in pats for m in rx.finditer(script)]
need(not plain, 'guard patterns match %r' % plain[:4])
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(script)
print('\n'.join(sums))
print(OUT.name, hashlib.sha256(script.encode('utf-8')).hexdigest())
