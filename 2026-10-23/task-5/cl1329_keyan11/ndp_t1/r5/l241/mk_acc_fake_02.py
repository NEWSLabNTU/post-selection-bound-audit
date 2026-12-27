"""Local stand-in for a smoke test of acc_t1s8.py (research 11, 2026-12-24, PC only; my own tooling).
usage: python -I -B mk_acc_fake_02.py <r13q walk out folder> <new folder> [r07like]
As mk_acc_fake_01.py (two fake roots, r08 with early_seal and r03, the admin and journal files acc_t1s8.py reads), but
the seed files and the seal files are the PC walk r13q's own files (invented data through the real reader and seal37),
so that row E7 scans real-shaped rows.  With the third argument 'r07like', every seal row of the first seed gets
'slots' = 30 integer ids (the r07 shape, which must pass E7) and one row of the second seed gets a field of 30 floats
(which must fail E7).  The export program cannot pass its host check on the PC, so E4 is expected to FAIL there."""
import hashlib, json, os, shutil, sys, time
from pathlib import Path

src, base = Path(sys.argv[1]), Path(sys.argv[2])
mode = sys.argv[3] if len(sys.argv) > 3 else ''
assert mode in ('', 'r07like')
base.mkdir()
SEEDS = ('20261006', '20261007', '20261008')
J = ['begin'] + [k + '-' + s for s in SEEDS for k in ('reserve', 'accepted', 'closed')] + ['primary', 'supplement', 'complete']
enc = lambda x: json.dumps(x, sort_keys=True).encode()
sha = lambda b: hashlib.sha256(b).hexdigest()
t = time.time_ns() - 3600 * 10**9


def edit_rows(p, f):
    rows = [json.loads(x) for x in p.read_bytes().splitlines() if x.strip()]
    rows = f(rows)
    p.write_bytes(b''.join(json.dumps(r).encode() + b'\n' for r in rows))


for name in ('r08', 'r03'):
    R = base / name
    for d in ('admin', 'journal', 'restricted'):
        (R / d).mkdir(parents=True)
    log, seal_log = [], []
    for i, s in enumerate(SEEDS):
        shutil.copytree(src / s, R / 'restricted' / s)
        t0, t1 = t + i * 100 * 10**9, t + i * 100 * 10**9 + 30 * 10**9
        log += [dict(t='seed start', seed=int(s), at_ns=t0), dict(t='policies start', seed=int(s), at_ns=t1 - 10**9),
                dict(t='policy start', seed=int(s), at_ns=t1), dict(t='policies end', seed=int(s), at_ns=t1 + 10**9, seconds=1.0),
                dict(t='seed written', seed=int(s), at_ns=t0 + 60 * 10**9)]
        if name == 'r08':
            d = R / 'restricted' / 'early_seal' / s
            shutil.copytree(src / 'early_seal' / s, d)
            if mode == 'r07like' and i == 0:
                edit_rows(d / 'actions.jsonl', lambda rows: [dict(r, slots=list(range(1000, 1030))) for r in rows])
            if mode == 'r07like' and i == 1:
                edit_rows(d / 'actions.jsonl', lambda rows: [dict(rows[0], extra=[0.25] * 30)] + rows[1:])
            os.utime(d / 'SEAL.json', ns=(t0 + 10 * 10**9, t0 + 10 * 10**9))
            seal_log += [[int(s), 'sealed', 3], [int(s), 'compare equal', '']]
    (R / 'admin' / 'log.jsonl').write_bytes(b''.join(enc(x) + b'\n' for x in log))
    (R / 'admin' / 'result.json').write_bytes(enc(dict(status='complete', judge=dict(ok=True, lines=['a', 'b']), journal=J,
                                                       seal_log=seal_log, timing={'G_direct': {}}, peak_bytes=2048,
                                                       seed_peaks={s: 2048 for s in SEEDS})))
    (R / 'admin' / 'exit.json').write_bytes(enc(dict(rc=0, maxrss_kib=1000, elapsed_ns=5 * 10**9, user_s=1.0, system_s=0.5)))
    (R / 'journal' / 'primary').write_bytes(b'{"fake": 1}')
    (R / 'journal' / 'begin').write_bytes(b'{"pin": "' + b'ab' * 32 + b'"}')
print('FAKE', base, mode or 'plain')
