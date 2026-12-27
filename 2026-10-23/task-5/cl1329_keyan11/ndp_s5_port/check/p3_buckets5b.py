"""PC only, research 11, 2026-12-22. Property 3: each of the 20 buckets runs exactly once; a missing or repeated
bucket is rejected.  Three layers, each with cases that must pass and cases that must fail:
  plan    lanes5.plan_check: the 3-lane plan and the serial plan pass; a plan missing bucket 7, repeating bucket 7,
          with bucket 0 not last, or with bucket 0 in two lanes must raise.
  packets lanes5.collect on the 19 real packets of a finished PC run: all 19 pass; one missing, one repeated, one extra,
          one altered byte, one mislabelled and one from another run context must each raise.
  claim   rec5.Recorder.prepare on the finished run root for each lane: must refuse (the per-bucket use records exist),
          and must leave every file of the run root unchanged.
usage: p3_buckets5.py <code root> <finished run root> <out json (new)>; exit 0 if every case behaves as stated."""
import hashlib, json, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
code, run, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
f = out.open('x', encoding='utf8')
import fixture5b as F
X = F.load(code)
import lanes5, rec5
import s5_buckets_pc as B
assert Path(lanes5.__file__).resolve().parent == code and Path(rec5.__file__).resolve().parent == code
e = X.engine
cases = []


def case(layer, name, expect, fn):
    try:
        fn()
        got = 'pass'
    except ValueError:
        got = 'reject'
    cases.append(dict(layer=layer, case=name, expect=expect, got=got, ok=got == expect))


L3 = {k: list(v) for k, v in lanes5.LANES3.items()}
case('plan', 'three lanes as planned', 'pass', lambda: lanes5.plan_check(L3))
case('plan', 'serial', 'pass', lambda: lanes5.plan_check({k: list(v) for k, v in lanes5.SERIAL.items()}))
case('plan', 'bucket 7 missing', 'reject', lambda: lanes5.plan_check(dict(L3, A=[1, 4, 5, 6, 8, 9])))
case('plan', 'bucket 7 repeated', 'reject', lambda: lanes5.plan_check(dict(L3, B=[2, 7, 10, 11, 12, 13, 14, 15])))
case('plan', 'bucket 0 not last', 'reject', lambda: lanes5.plan_check(dict(L3, C=[3, 16, 17, 0, 18, 19])))
case('plan', 'bucket 0 in two lanes', 'reject', lambda: lanes5.plan_check(dict(L3, A=[1, 4, 5, 6, 7, 8, 9, 0])))

ctx = 'pc-' + run.name
P = run / 'restricted/packets'
good = []
for j in range(1, 20):
    d = json.loads((P / ('b%02d.done' % j)).read_bytes())
    good.append((j, (P / ('b%02d.pkl' % j)).read_bytes(), d['sha256']))
case('packets', 'all 19', 'pass', lambda: lanes5.collect(e, B, ctx, list(good)))
case('packets', 'bucket 5 missing', 'reject', lambda: lanes5.collect(e, B, ctx, [x for x in good if x[0] != 5]))
case('packets', 'bucket 5 repeated in place of 6', 'reject',
     lambda: lanes5.collect(e, B, ctx, [x if x[0] != 6 else good[4] for x in good]))
case('packets', 'bucket 5 twice (extra)', 'reject', lambda: lanes5.collect(e, B, ctx, list(good) + [good[4]]))
alt = bytearray(good[4][1])
alt[len(alt) // 2] ^= 1
case('packets', 'bucket 5 one byte altered', 'reject',
     lambda: lanes5.collect(e, B, ctx, [x if x[0] != 5 else (5, bytes(alt), x[2]) for x in good]))
case('packets', 'bucket 5 bytes labelled 6', 'reject',
     lambda: lanes5.collect(e, B, ctx, [x if x[0] != 6 else (6, good[4][1], good[4][2]) for x in good]))
case('packets', 'other run context', 'reject', lambda: lanes5.collect(e, B, ctx + '-other', list(good)))


def tree():
    return {p.relative_to(run).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(run.rglob('*')) if p.is_file()}


before = tree()
for lane in L3:
    r = rec5.Recorder(run, lane, L3, ctx)
    try:
        r.prepare()
        got = 'pass'
    except (FileExistsError, ValueError):
        got = 'reject'
    cases.append(dict(layer='claim', case='lane %s again on the finished root' % lane, expect='reject', got=got, ok=got == 'reject'))
after = tree()
cases.append(dict(layer='claim', case='run root unchanged', expect='pass', got='pass' if before == after else 'reject',
                  ok=before == after))
# Version b: the waiting lane refuses to wait for a bucket whose owner lane has already ended (outer exit record
# present, rc 0) without its completion line; it accepts when every completion line is present.
import shutil, tempfile


class _NoStop:
    def guard(self):
        pass


def wait_case(name, expect, drop):
    tmp = Path(tempfile.mkdtemp(dir=str(out.parent)))
    (tmp / 'admin').mkdir()
    shutil.copytree(P, tmp / 'restricted/packets')
    for j in drop:
        (tmp / 'restricted/packets' / ('b%02d.done' % j)).unlink()
    for lane in ('A', 'B'):
        (tmp / 'admin' / (lane + '.exit.json')).write_text(json.dumps(dict(lane=lane, rc=0)) + '\n')
    r = rec5.Recorder(tmp, 'C', L3, ctx)
    r.POLL_S = 0
    r.log = lambda *a, **k: None
    case('wait', name, expect, lambda: r.wait_packets(_NoStop(), range(1, 20)))


wait_case('owners ended, all 19 present', 'pass', [])
wait_case('owner A ended, bucket 5 never completed', 'reject', [5])
ok = all(c['ok'] for c in cases)
rec = dict(code=str(code), run=str(run), cases=cases, result='PASS' if ok else 'FAIL')
f.write(json.dumps(rec, indent=1) + '\n')
f.close()
for c in cases:
    print('%-8s %-40s expect %-6s got %-6s %s' % (c['layer'], c['case'], c['expect'], c['got'], 'ok' if c['ok'] else 'WRONG'))
print('RESULT:', rec['result'])
sys.exit(0 if ok else 1)
