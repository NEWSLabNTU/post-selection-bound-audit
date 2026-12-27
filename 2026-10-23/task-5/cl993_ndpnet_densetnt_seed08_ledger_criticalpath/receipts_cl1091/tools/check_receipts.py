"""CL1091 local checks. Nothing is sent to a server; the ledgers themselves are never opened.

  python -B check_receipts.py selftest <out txt>                       stand-in data: one good case, one changed field per property
  python -B check_receipts.py real <out txt> <listing record> <06 record> <07 record> <08 record>
real also writes receipts/receipt_<seed>.json (the original bytes, never overwritten) and repeats the changed-field cases on the real data.
Properties: P1 receipt bytes, P2 ledger not changing while hashed, P3 receipt size = ledger size, P4 scripts only read,
X1 whole-file digest = the digest the ledger program wrote in its receipt, X2 receipt header = the header stored in the ledger
(read for CL1076, rows/s0_meta_<seed>.json), X3 row count and listing size."""
import base64, copy, hashlib, json, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent; CP = H.parent
SEEDS = ('20261006', '20261007', '20261008')
ROWS = 3299254   # cl1084_g INPUTS_E7_DENSE.md, volume paragraph; the same count in n0_entry/records/dense08_final_133_01.txt line 16
SCRIPTS = ('scripts/read133_receipts_01.sh', 'scripts/sha133_ledger_01.sh')
WRITERS = re.compile(r'>|\b(tee|rm|rmdir|mv|cp|mkdir|touch|dd|ln|chmod|chown|truncate|install|rsync|scp|tar|kill|pkill|sudo|sqlite3|python3?|sed|perl|git|tmux|nohup|setsid)\b')
sha = lambda b: hashlib.sha256(b).hexdigest()
out = []


def say(*a):
    out.append(' '.join(str(x) for x in a)); print(out[-1], flush=True)


def checks(x, seed):
    """x: the facts of one seed. Returns [(property, ok, observed, expected)]."""
    r = json.loads(x['receipt_bytes'])
    res = [('P1 receipt digest on the PC = on 133', sha(x['receipt_bytes']) == x['receipt_sha'], sha(x['receipt_bytes']), x['receipt_sha']),
           ('P1 receipt size on the PC = on 133', len(x['receipt_bytes']) == x['receipt_size'], len(x['receipt_bytes']), x['receipt_size']),
           ('P2 ledger size and time before = after', x['before'] == x['after'], x['after'], x['before']),
           ('P3 sqlite_bytes in the receipt = real size', r['sqlite_bytes'] == int(x['after'].split()[0]), r['sqlite_bytes'], int(x['after'].split()[0])),
           ('X1 whole-file digest = prediction_sha256 in the receipt', x['sha'] == r['prediction_sha256'], x['sha'], r['prediction_sha256'])]
    head = {k: v for k, v in r.items() if k not in ('predictions', 'sqlite_bytes', 'prediction_sha256')}
    diff = sorted(k for k in set(head) | set(x['meta']) if head.get(k) != x['meta'].get(k))
    res.append(('X2 receipt header = header stored in the ledger', not diff and str(head.get('seed')) == seed, diff, []))
    res.append(('X3 rows', r['predictions'] == ROWS, r['predictions'], ROWS))
    res.append(('X3 size and time in the listing = before the digest', x['listed'] == x['before'], x['before'], x['listed']))
    return res


def scan(text):
    """P4: command lines of a remote script that could write (comment lines are not commands)."""
    return [l for l in text.splitlines() if not l.startswith('#') and WRITERS.search(l)]


def changed(x):
    """One changed field per property; each must make exactly the named property fail."""
    def edit(**kw):
        y = copy.deepcopy(x); y.update(kw); return y
    def rec(k, f):
        r = json.loads(x['receipt_bytes']); r[k] = f(r[k]); b = json.dumps(r, indent=2).encode()
        return edit(receipt_bytes=b, receipt_sha=sha(b), receipt_size=len(b))
    b = x['receipt_bytes']; flip = lambda s: ('0' if s[0] != '0' else '1') + s[1:]
    s = x['after'].split(); ns = s[2][:-1] + ('0' if s[2][-1] != '0' else '1')
    return [('P1', edit(receipt_bytes=b[:-1] + b' }' if b.endswith(b'}') else b + b' ')),
            ('P2', edit(after=' '.join([s[0], s[1], ns] + s[3:]))),
            ('P3', rec('sqlite_bytes', lambda v: v + 1)),
            ('X1', rec('prediction_sha256', flip)),
            ('X2', rec('adapter_sha256', flip)),
            ('X3', rec('predictions', lambda v: v - 1))]


def judge(data, texts):
    ok = True
    for seed in SEEDS:
        for name, good, obs, exp in checks(data[seed], seed):
            ok &= good; say('PASS' if good else 'FAIL', seed, name, '| observed', obs, '| expected', exp)
        for prop, y in changed(data[seed]):
            bad = sorted({n[:2] for n, g, _, _ in checks(y, seed) if not g}); good = bad == [prop]
            ok &= good; say('CONTROL', seed, prop, 'changed field: failing properties', bad, 'as required' if good else 'NOT AS REQUIRED')
    for name, t in texts.items():
        hit = scan(t); ok &= not hit
        say('PASS' if not hit else 'FAIL', 'P4', name, 'lines that could write', len(hit), 'of', len(t.splitlines()), 'expected 0', hit)
        for add in ('echo x > /var/tmp/y', 'sqlite3 "$F" .schema'):
            got = scan(t + add + '\n'); good = got == [add]; ok &= good
            say('CONTROL', 'P4', name, 'with one line added:', got, 'as required' if good else 'NOT AS REQUIRED')
    say('RESULT', 'PASS' if ok else 'FAIL')
    return ok


def stand_in():
    data = {}
    for i, seed in enumerate(SEEDS):
        meta = dict(model='densetnt', seed=int(seed), adapter_sha256=sha(b'a%d' % i)); lib = sha(b'lib%d' % i); size = 1000 + i
        b = json.dumps(dict(**meta, predictions=ROWS, sqlite_bytes=size, prediction_sha256=lib), indent=2).encode()
        st = f'{size} 2026-12-07 11:23:00.123456789 +0800'
        data[seed] = dict(receipt_bytes=b, receipt_sha=sha(b), receipt_size=len(b), before=st, after=st, listed=st, sha=lib, meta=meta)
    return data


def one(rx, text, what):
    m = re.findall(rx, text, re.M); assert len(m) == 1, (what, len(m)); return m[0]


def real(listing, recs):
    t = Path(listing).read_text(encoding='utf-8'); assert re.search(r'^PC_END .* EXIT 0$', t, re.M), listing
    data = {}
    for seed, rec in zip(SEEDS, recs):
        u = Path(rec).read_text(encoding='utf-8'); assert re.search(r'^PC_END .* EXIT 0$', u, re.M), rec
        assert one(r'^NOW \S+ HOST \S+ SEED (\d+)$', u, 'seed') == seed
        part = one(rf'^DIR (\S+/ledger_densetnt_{seed}\n(?:(?!DIR |DF$).*\n)+)', t, 'dir'); path = part.splitlines()[0] + '/predictions.sqlite'
        strip = lambda s: s.rsplit(' ', 1)[0]; before, after = (one(rf'^{k} (.+)$', u, k) for k in ('BEFORE', 'AFTER'))
        assert before.endswith(path) and after.endswith(path)
        st = one(r'^RECEIPT_STAT (\d+) ', part, 'stat')
        ls = one(r'^\S+ +\d+ \S+ +\S+ +(\d+) (\S+) (\S+) (\S+) predictions\.sqlite$', part, 'ls')
        data[seed] = dict(receipt_bytes=base64.b64decode(one(r'^RECEIPT_B64 (\S+)$', part, 'b64'), validate=True),
                          receipt_sha=one(r'^RECEIPT_SHA ([0-9a-f]{64}) ', part, 'sha'), receipt_size=int(st), before=strip(before), after=strip(after),
                          listed=' '.join(ls), sha=one(rf'^SHA ([0-9a-f]{{64}})  {re.escape(path)}$', u, 'ledger sha'),
                          meta=json.loads((CP / f'dense_s0pre118/rows/s0_meta_{seed}.json').read_text(encoding='utf-8')))
    return data


mode, dest = sys.argv[1], Path(sys.argv[2]); assert not dest.exists()
texts = {s: (H / s).read_bytes().decode() for s in SCRIPTS}
say('TOOL', sha(Path(__file__).read_bytes()), 'MODE', mode)
if mode == 'selftest':
    ok = judge(stand_in(), texts)
else:
    data = real(sys.argv[3], sys.argv[4:7]); ok = judge(data, texts)
    (H / 'receipts').mkdir(exist_ok=True)
    for seed in SEEDS:
        p = H / 'receipts' / f'receipt_{seed}.json'
        with p.open('xb') as f: f.write(data[seed]['receipt_bytes'])
        say('SAVED', seed, p.relative_to(CP).as_posix(), p.stat().st_size, sha(p.read_bytes()), 'equal to 133', sha(p.read_bytes()) == data[seed]['receipt_sha'])
dest.write_bytes(('\n'.join(out) + '\n').encode())
raise SystemExit(0 if ok else 1)
