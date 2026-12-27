"""Synthetic records for close05_body.py: one complete closing, and copies with one fault each. Writes into a new
folder given on the command line; made-up values only. Usage: python3 -IBS close05_synth.py <new folder> <body>"""
import hashlib, json, os, sys, types
from pathlib import Path

T, body = Path(sys.argv[1]), Path(sys.argv[2])
m = types.ModuleType('body')
exec(compile(body.read_text('utf-8'), str(body), 'exec'), vars(m))
sha = m.sha
enc = lambda o: json.dumps(o, sort_keys=True, separators=(',', ':')).encode()
RUN = 'HP07-a05'
os.umask(0o077)
T.mkdir()


def put(p, b, mode=0o400):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    p.chmod(mode)


def make(name, fault=None):
    root = T / name
    d, b = root / 'order', root / 'base'
    pair, coord = b / 'pair', b / (RUN + '.coord')
    pend = enc([RUN, 'g', 'h', 'p', 'PENDING_PC', 1])
    proof = sha(pend)
    ident = dict(parent=1, coord='c', release='ab' * 32, schedule='cd' * 32, expires_ns=9)
    fields = dict(P=dict(run=RUN), PA=dict(run=RUN), CL253=dict(pending_sha=proof), origin=dict(pending_sha=proof), outer=dict(proof=proof))
    prev, pins = ident['release'], {}
    stop = 5 if fault == 'cut' else 7
    for k in m.ORDER[:stop]:
        if k == 'durable':
            fields[k] = dict(pending_sha=proof, proofs=dict(pins))
        if k == 'close':
            fields[k] = dict(run=RUN, retry=False, state='ACCOUNTED_ONLY', technical_independence=False, pending=proof)
        raw = enc([k, ident, 'ef' * 32 if fault == 'link' and k == 'outer' else prev, fields[k]])
        put(coord / k, raw)
        pins[k] = prev = sha(raw)
    put(d / 'order', b'order')
    put(b / (RUN + '.slot24'), b'order')
    if fault != 'running':
        put(d / 'outer.exit', b'0 2026-12-20T00:00:00+08:00\n' if fault != 'parent1' else b'1 2026-12-20T00:00:00+08:00\n')
    put(pair / (RUN + '.exit'), enc([RUN, 2, 3, 0, proof, 4]))
    if fault != 'cut':
        put(d / 'settled', enc(dict(close='12' * 32 if fault == 'settled' else pins['close'], pid=1, when=2)))
    for k in ('intent', 'first.fd', 'cpu.closed', 'admin.closed'):
        put(pair / RUN / k, b'x')
    put(pair / RUN / 'pending.pc', pend)
    for s in (20261006, 20261007, 20261008):
        for k, t in (('lease', ''), ('claim', ''), ('gpu', '_0'), ('gpu', '_1')):
            if not (fault == 'lease' and s == 20261008 and t == '_1'):
                put(pair / ('%s.%s%d%s' % (RUN, k, s, t)), b'x')
    return m.judge(d, b, RUN, 'pair')


bad = 0
for fault, want in ((None, 'CLOSED_OK'), ('running', 'RUNNING'), ('link', 'INCONSISTENT'), ('settled', 'INCONSISTENT'),
                    ('lease', 'INCONSISTENT'), ('cut', 'INCONSISTENT'), ('parent1', 'INCONSISTENT')):
    got, out = make(fault or 'good', fault)
    ok = got == want
    bad += not ok
    print('ok ' if ok else 'BAD', fault or 'good', got, out.get('problems'))
print('SYNTH', 'PASS' if not bad else 'FAIL')
