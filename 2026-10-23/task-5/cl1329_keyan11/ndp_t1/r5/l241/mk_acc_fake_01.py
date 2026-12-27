"""Local stand-in for a smoke test of acc_t1s7.py (research 11, 2026-12-24, PC only; my own tooling).
usage: python -I -B mk_acc_fake_01.py <new folder>
Writes two tiny fake roots, r07 (with early_seal) and r03, with the file names acc_t1s7.py reads; every content is made
up here (no real data).  The export program cannot pass its host check on the PC, so E4 is expected to FAIL there."""
import hashlib, json, os, sys, time
from pathlib import Path

base = Path(sys.argv[1])
base.mkdir()
SEEDS = ('20261006', '20261007', '20261008')
J = ['begin'] + [k + '-' + s for s in SEEDS for k in ('reserve', 'accepted', 'closed')] + ['primary', 'supplement', 'complete']
enc = lambda x: json.dumps(x, sort_keys=True).encode()
sha = lambda b: hashlib.sha256(b).hexdigest()
t = time.time_ns() - 3600 * 10**9
for name in ('r07', 'r03'):
    R = base / name
    for d in ('admin', 'journal', 'restricted'):
        (R / d).mkdir(parents=True)
    log, seal_log = [], []
    for i, s in enumerate(SEEDS):
        out = R / 'restricted' / s
        out.mkdir()
        acts, comp = ('fake actions %s\n' % s).encode() * 3, ('fake npz %s' % s).encode()
        (out / 'actions.jsonl').write_bytes(acts)
        (out / 'components.npz').write_bytes(comp)
        (out / 'seed.json').write_bytes(enc(dict(seed=int(s), x=i, controls={'c': 1})))
        t0, t1 = t + i * 100 * 10**9, t + i * 100 * 10**9 + 30 * 10**9
        log += [dict(t='seed start', seed=int(s), at_ns=t0), dict(t='policies start', seed=int(s), at_ns=t1 - 10**9),
                dict(t='policy start', seed=int(s), at_ns=t1), dict(t='policies end', seed=int(s), at_ns=t1 + 10**9, seconds=1.0),
                dict(t='seed written', seed=int(s), at_ns=t0 + 60 * 10**9)]
        if name == 'r07':
            d = R / 'restricted' / 'early_seal' / s
            d.mkdir(parents=True)
            (d / 'actions.jsonl').write_bytes(acts)
            (d / 'components.npz').write_bytes(comp)
            (d / 'seed.json').write_bytes(enc(dict(seed=int(s), x=i)))
            files = {n: sha((d / n).read_bytes()) for n in ('actions.jsonl', 'components.npz', 'seed.json')}
            (d / 'SEAL.json').write_bytes(enc(dict(seed=int(s), stage='before policy training', files=files)))
            os.utime(d / 'SEAL.json', ns=(t0 + 10 * 10**9, t0 + 10 * 10**9))
            (d / 'compare.json').write_bytes(enc(dict(seed=int(s), ok=True, differs=[])))
            seal_log += [[int(s), 'sealed', 3], [int(s), 'compare equal', '']]
    (R / 'admin' / 'log.jsonl').write_bytes(b''.join(enc(x) + b'\n' for x in log))
    (R / 'admin' / 'result.json').write_bytes(enc(dict(status='complete', judge=dict(ok=True, lines=['a', 'b']), journal=J,
                                                       seal_log=seal_log, timing={'G_direct': {}}, peak_bytes=2048,
                                                       seed_peaks={s: 2048 for s in SEEDS})))
    (R / 'admin' / 'exit.json').write_bytes(enc(dict(rc=0, maxrss_kib=1000, elapsed_ns=5 * 10**9, user_s=1.0, system_s=0.5)))
    (R / 'journal' / 'primary').write_bytes(b'{"fake": 1}')
    (R / 'journal' / 'begin').write_bytes(b'{"pin": "' + b'ab' * 32 + b'"}')
print('FAKE', base)
