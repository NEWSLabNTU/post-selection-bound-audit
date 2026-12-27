"""Made-up data only. Merge of the set prp (07 fails the gate, 06 and 08 pass) through the real functions, then the real acceptance program.
Cases: right; offered without 08; no beside(); 06's endpoint record with another list digest (in memory only)."""
import copy, json, os, subprocess, sys, time
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
HERE = Path(__file__).resolve().parent
Q = HERE.parents[3] / 'first_read_final'
sys.path[:0] = [str(Q / 'code')]
import numpy as np
import mtr_parent29, mtr_sink40 as sink, paper29, staged_r11 as staged, endpoint40
from fit29 import dual
H = lambda b: sha256(b).hexdigest()
SEEDS = (20261006, 20261007, 20261008)
out = HERE / ('out_' + sys.argv[1])
st = {s: json.loads((out / ('%d.json' % s)).read_bytes()) for s in SEEDS}
ids, index = tuple(st[SEEDS[0]]['ids']), st[SEEDS[0]]['index']

draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, len(ids), size=(20000, len(ids))).astype(np.int16)


if len(sys.argv) > 2:                                    # the same numbers, stored column by column
    draws = np.asfortranarray(draws)
print('draws C order', draws.flags.c_contiguous, draws.dtype, draws.strides)


def merge(name, offered=SEEDS, beside=True, spoil=False):
    parts = {s: staged.restore(x['handed'], lambda arm, s=s: (out / str(s) / arm).read_bytes(), index) for s, x in st.items()}
    if spoil:
        parts[SEEDS[0]].endpoint['order_sha256'] = 'ab' * 32
    r = staged.combined(parts, ids, draws, index)
    if beside:
        staged.beside(r, parts, ids)
    pairs = staged.paired(r, parts, draws)
    folder = HERE / ('joint_' + name + time.strftime('_%H%M%S'))
    folder.mkdir()
    keep = NS(put=lambda p, b: (open(p, 'xb').write(b), H(b))[1], sync=lambda r: None, checked=lambda p, h: None,
              verified_private_aggregate_root=lambda: folder, bind_aggregate_member=lambda a, b: True)
    ticks = iter(range(1, 10 ** 6))
    try:
        got = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, keep, keep, lambda: next(ticks), offered=offered, paired=pairs)[:2]
    except Exception as e:
        got = (type(e).__name__, str(e))
    args = []
    for s in SEEDS:
        h = HERE / ('handed_%s_%d.json' % (sys.argv[1], s))
        if not h.exists():
            h.write_text(json.dumps(dict(release='0' * 64, seed=s, handed=st[s]['handed'], folders=[str(out / str(s))], acceptance=0, judged='none', open=st[s]['open'])), 'utf-8')
        args += [str(h), str(out / str(s))]
    p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/check_extra42.py'), str(folder)] + args, capture_output=True)
    print('====', name, '| finish', got, '| members', len(list(folder.iterdir())), '| check_extra42 rc', p.returncode)
    print(p.stdout.decode('utf-8', 'replace')[-1500:], p.stderr.decode('utf-8', 'replace')[-800:])
    e = getattr(r, 'endpoint', None)
    if name == 'spoiled':
        print({k: v for k, v in vars(r).items() if False}, sorted(vars(r)))
    return r


merge('layout' if len(sys.argv) > 2 else 'set_' + sys.argv[1])
