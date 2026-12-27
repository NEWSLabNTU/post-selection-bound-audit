nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
cat > /home/thsxw/mtr_eval_118_20261212/void_move_gpu0s.py <<'PYEND'
"""Rename (never copy, never delete) the nine items left by the void run of 2026-12-12 14:17 into _void_20261212_gpu0s.
One void folder per file system, because a rename cannot cross file systems.  Lists every file with its digest before and after."""
import hashlib
import json
import os
import sys

E = '/home/thsxw/mtr_eval_118_20261212'
N = '/home/thsxw/labdrive_home/mtr_formal/nuplan'
V = '_void_20261212_gpu0s'
ITEMS = [(E, 'prod_r1/jobs/checks_gpu0s'), (E, 'prod_r1/tools/ledger_4090_r4.py'), (E, 'prod_r1/tools/chain_checks_r2.sh'), (E, 'prod_r1/log/checks_gpu0s'),
         (E, 'prod_r1/ctl/gpu0_formal_off_w1_s06'), (E, 'prod_r1/ctl/gpu0_cert_off_s06'), (E, 'prod_r1/spool/gpu0_formal_off_w1_s06'),
         (N, 'eval_4090_checks_20261212/gpu0_formal_off_w1_s06'), (N, 'eval_4090_checks_20261212/gpu0_cert_off_s06')]


def listing(base_of):
    out = []
    for root, rel in ITEMS:
        top = os.path.join(base_of(root), rel)
        if not os.path.lexists(top):
            sys.exit('missing: ' + top)
        paths = [top]
        for d, ds, fs in os.walk(top):
            paths += [os.path.join(d, x) for x in ds + fs]
        for p in sorted(paths):
            isdir = os.path.isdir(p)
            h = '' if isdir else hashlib.sha256(open(p, 'rb').read()).hexdigest()
            out.append([root, os.path.relpath(p, base_of(root)), 'dir' if isdir else os.path.getsize(p), h])
    return out


def save(name, rows):
    for root in (E, N):
        with open(os.path.join(root, V, name), 'x') as f:
            f.write(''.join('%s\t%s\t%s\n' % (r[2], r[3], r[1]) for r in rows if r[0] == root))


for root in (E, N):
    if os.path.lexists(os.path.join(root, V)):
        sys.exit('void folder exists')
before = listing(lambda r: r)
for root in (E, N):
    os.mkdir(os.path.join(root, V))
save('LIST_BEFORE.tsv', before)
for root, rel in ITEMS:
    src, dst = os.path.join(root, rel), os.path.join(root, V, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.stat(src).st_dev != os.stat(os.path.dirname(dst)).st_dev or os.path.lexists(dst):
        sys.exit('not a plain rename: ' + src)
    os.rename(src, dst)
    print('MOVED', src, '->', dst)
after = listing(lambda r: os.path.join(r, V))
save('LIST_AFTER.tsv', after)
for r in after:
    print('AFTER', json.dumps(r[1:]))
print('ITEMS', len(ITEMS), 'ENTRIES', len(before), 'FILES', sum(r[2] != 'dir' for r in before), 'BYTES', sum(r[2] for r in before if r[2] != 'dir'))
print('LISTS_EQUAL', before == after, 'SOURCES_GONE', not any(os.path.lexists(os.path.join(a, b)) for a, b in ITEMS))
PYEND
/home/thsxw/cl820/cl823/venv/bin/python -B /home/thsxw/mtr_eval_118_20261212/void_move_gpu0s.py
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
(cd $P && sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_UNCHANGED)
ls -d $P/ctl/gpu0* $P/spool/gpu0* $P/jobs/*gpu0* $P/log/*gpu0* /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0* 2>/dev/null
echo VOID_DONE
