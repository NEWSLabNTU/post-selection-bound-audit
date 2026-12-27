"""Synthetic check of ndpx3.py, the NDPNet T1 export (research 11, 2026-12-23, PC only; no real data).
usage: test_ndpx_03.py <ndpx3.py sha256> <synthetic output folder> <its PC journal folder>
                       <two-of-three output folder> <its PC journal folder>
Version 3 of test_ndpx_01.py: imports ndpx3 and runs every check of test_ndpx_02 unchanged on the three-pass output
(out_r8q_good01); then, on the walk_t1_r9q 'fail07' output (out_r9q_fail01: seed 20261007 failed its usability gate),
A4 acceptance (passing [06, 08], gates for all three, the failing seed's summary, controls and endpoint cells not
exported, pooled endpoint block with the two-of-three label) and single-field violations R12-R15.
Version 2 of test_ndpx_01.py: imports ndpx2; R9 now reverses the pooled band (a seed cell has no band); adds R10
(negative standard error) and R11 (a seed cell with an extra field).  Nothing else changed.
Inputs: the r8q walk outputs (out_r8q_good01: written by the real entry r4 on synthetic truth, window ids 'fixture...')
and the journal the real t1_site classes committed there (walk_r8q_good01.json.journal).  The PC fixture has fewer than
two outside candidates per window, so the reader wrote none of the alignment/additive fields; this test puts them into
each seed.json summary in the reader's bootstrap format (statistics_core.bootstrap: n, mean, ci95, median, q25, q75,
median_ci95; n <= 4 kept as {'n': n} by main.py 217) and re-pins the receipts in joint.json.  It also puts canary keys
the export must not copy.  Then: one acceptance; single-field violations that must hold; the endpoint aggregates
absent or failed (recorded, not held).  The 241 reader part (consume) is not run here (Linux file API)."""
import copy, hashlib, json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'ndpx3.py').read_bytes()).hexdigest() == sys.argv[1]
sys.path.insert(0, str(HERE))
import ndpx3 as x

SRC, JRN = Path(sys.argv[2]), Path(sys.argv[3])
SRC2, JRN2 = Path(sys.argv[4]), Path(sys.argv[5])
ATTEMPT = 'NDPNet-T1-REHEARSAL-r00'
CANARY = 'CANARY_NOT_LISTED'
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print('%s %s %s' % ('OK  ' if ok else 'FAIL', name, detail))


def base_files(src=None, jrn=None):
    src, jrn = src or SRC, jrn or JRN
    f = {'journal/primary': (jrn / 'primary').read_bytes()}
    for p in x.REQUIRED[1:] + x.OPTIONAL:
        f[p] = (src / p[len('restricted/'):]).read_bytes()
    return f


def cell(i, n):
    if n <= 4:
        return {'n': n}
    m = (i + 1) / 7.0
    return dict(n=n, mean=m, ci95=[m - 0.5, m + 0.5], median=m - 0.1, q25=m - 0.3, q75=m + 0.3,
                median_ci95=[m - 0.6, m + 0.4])


def inject(files):
    """The 19 fields into each seed summary (one absent, one with n <= 4), canaries, receipts re-pinned."""
    j = json.loads(files['restricted/joint.json'])
    expected = {}
    for si, s in enumerate(x.SEEDS):
        p = 'restricted/%s/seed.json' % s
        d = json.loads(files[p])
        st = d['summary']
        exp = {}
        for i, k in enumerate(x.FIRST_READ):
            if k == 'W':
                exp[k] = st.get(k)
                continue
            if s == '20261008' and k == 'alignment_raw_D':
                exp[k] = None
                continue
            n = 3 if (s == '20261007' and k == 'holdout_R2') else 40 + i + si
            st[k] = cell(i + 10 * si, n)
            exp[k] = st[k]
        st[CANARY] = cell(1, 99)
        d['controls']['first'][CANARY] = {'n': 5, 'mean_mm': 1.0, 'acted': 1, 'rate': 0.2}
        expected[s] = exp
        files[p] = json.dumps(d, sort_keys=True).encode()
        j['receipts'][s] = hashlib.sha256(files[p]).hexdigest()
    files['restricted/joint.json'] = json.dumps(j, sort_keys=True).encode()
    return files, expected


def reader(files):
    seen = set()

    def read(path, optional=False):
        x.need(path in (x.OPTIONAL if optional else x.REQUIRED) and path not in seen, 'path')
        seen.add(path)
        b = files.get(path)
        x.need(b is not None or optional, 'file')
        return b
    return read, seen


def attempt(files, primary=None):
    read, seen = reader(files)
    cfg = json.loads(files['restricted/20261006/seed.json'])['binding']
    try:
        out = x.frame(ATTEMPT, 'synthetic binding',
                      x.project(read, primary or hashlib.sha256(files['journal/primary']).hexdigest(), cfg, ATTEMPT))
        return 'ok', out, seen
    except x.Hold as e:
        return 'hold', e.args[0], seen


good, expected = inject(base_files())

# 1 acceptance
kind, out, seen = attempt(dict(good))
check('A1 accepted', kind == 'ok', '' if kind == 'ok' else out)
if kind == 'ok':
    doc = json.loads(out)
    g = doc['groups']
    check('A1 files read = required + optional', seen == set(x.REQUIRED + x.OPTIONAL), str(len(seen)))
    for s in x.SEEDS:
        got = g['summary'][s]
        want = {k: (None if v is None else ({'n': v['n']} if set(v) == {'n'} else
                {q: v[q] for q in ('n', 'mean', 'ci95', 'median', 'q25', 'q75')})) for k, v in expected[s].items()}
        check('A1 %s 19 fields' % s, all(x.canon(got[k]) == x.canon(want[k]) for k in x.FIRST_READ),
              'absent->None, n<=4->{n}, median_ci95 dropped')
        check('A1 %s sumx2 stats present' % s, all(k in got for k in x.STATS + ('top_5pct_H_share',)))
    e = g['endpoint']
    check('A1 endpoint seeds complete', all(e[s]['status'] == 'complete' and set(e[s]['cells']) == set(x.FDE)
                                            for s in x.SEEDS))
    check('A1 endpoint pooled complete', e['joint']['status'] == 'complete' and set(e['joint']['pooled']) == set(x.FDE))
    text = out.decode('ascii')
    check('A1 no canary', CANARY not in text)
    check('A1 no window id, replicate, flag or eligible key', all(w not in text for w in
          ('fixture', 'replicates', 'N6_abstain', 'S_eligible', 'H_eligible', 'actions')))
    check('A1 projection status', g['projection']['status'] == 'complete', g['projection']['status'])
    check('A1 output size', len(out) <= 262144, str(len(out)))

# single-field violations
def must_hold(name, files, field, primary=None):
    kind, got, _ = attempt(files, primary)
    check(name, kind == 'hold' and got == field, '%s %s' % (kind, got if kind == 'hold' else ''))


f = dict(good)
rec = json.loads(f['journal/primary'])
rec['body']['rows'][0][8] = math.nextafter(rec['body']['rows'][0][8], math.inf)
f['journal/primary'] = json.dumps(rec, ensure_ascii=False, sort_keys=True).encode()
must_hold('R1 main-table B of 20261006 one ulp off', f, '20261006.C_eval')

must_hold('R2 primary record digest not the pinned one', dict(good), 'primary',
          primary=hashlib.sha256(b'another record').hexdigest())

f = dict(good)
d = json.loads(f['restricted/20261006/seed.json'])
d['checked'] = d['checked'] + 1
f['restricted/20261006/seed.json'] = json.dumps(d, sort_keys=True).encode()
must_hold('R3 seed.json changed, receipt not', f, '20261006.seed_sha256')

f = dict(good)
d = json.loads(f['restricted/endpoint_aggregates/joint.json'])
d['replicates'] = [0.0] * 2000
f['restricted/endpoint_aggregates/joint.json'] = json.dumps(d).encode()
must_hold('R4 per-draw values in the endpoint joint', f, 'fde.joint')

f = dict(good)
d = json.loads(f['restricted/endpoint_aggregates/20261006.json'])
d['frame'] = 29
f['restricted/endpoint_aggregates/20261006.json'] = json.dumps(d).encode()
must_hold('R5 endpoint frame 29 in place of 30', f, 'fde.20261006')

f = dict(good)
d = json.loads(f['restricted/endpoint_aggregates/joint.json'])
d['seeds']['20261007']['cells']['H_FDE']['point'] += 1.0
f['restricted/endpoint_aggregates/joint.json'] = json.dumps(d).encode()
must_hold('R6 endpoint joint copy differs from the seed file', f, 'fde.joint.20261007')

try:
    x.frame(ATTEMPT, 'b', {'w': [1, 2, 3, 4]})
    check('R7 list of four in the output', False, 'no hold')
except x.Hold as e:
    check('R7 list of four in the output', e.args[0] == 'output', e.args[0])

f = dict(good)
rec = json.loads(f['journal/primary'])
rec['attempt'] = 'NDPNet-T1-REHEARSAL-r09'
f['journal/primary'] = json.dumps(rec, ensure_ascii=False, sort_keys=True).encode()
must_hold('R8 primary record of another attempt', f, 'primary')

# endpoint aggregates absent or failed: recorded, not held
f = dict(good)
f['restricted/endpoint_aggregates/20261006.json'] = None
d = json.loads(f['restricted/endpoint_aggregates/joint.json'])
d = dict(analysis='endpoint_aggregates', status='failed', frame=30, passing=[20261006, 20261007, 20261008],
         pooled=None, failure=dict(stage='joint', category='seed_record_absent', seeds=[20261006]))
f['restricted/endpoint_aggregates/joint.json'] = json.dumps(d).encode()
kind, out, _ = attempt(f)
ok = kind == 'ok' and json.loads(out)['groups']['endpoint']['20261006'] == {'status': 'absent'} and \
    json.loads(out)['groups']['endpoint']['joint']['status'] == 'failed'
check('A2 one endpoint seed absent, joint failed: accepted, recorded', ok, kind)

f = dict(good)
for p in x.OPTIONAL:
    f[p] = None
kind, out, _ = attempt(f)
ok = kind == 'ok' and all(v == {'status': 'absent'} for v in json.loads(out)['groups']['endpoint'].values())
check('A3 no endpoint files: accepted, all absent', ok, kind)

f = dict(good)
d = json.loads(f['restricted/endpoint_aggregates/joint.json'])
lo, hi = d['pooled']['E_FDE']['ci95']
d['pooled']['E_FDE']['ci95'] = [hi + 1.0, lo]
f['restricted/endpoint_aggregates/joint.json'] = json.dumps(d).encode()
must_hold('R9 pooled endpoint band reversed', f, 'fde.joint.pooled.E_FDE')

f = dict(good)
d = json.loads(f['restricted/endpoint_aggregates/20261006.json'])
d['cells']['W2_FDE']['se_mm'] = -1.0
f['restricted/endpoint_aggregates/20261006.json'] = json.dumps(d).encode()
must_hold('R10 negative standard error in a seed cell', f, 'fde.20261006.W2_FDE')

f = dict(good)
d = json.loads(f['restricted/endpoint_aggregates/20261006.json'])
d['cells']['H_FDE']['ci95'] = [0.0, 1.0]
f['restricted/endpoint_aggregates/20261006.json'] = json.dumps(d).encode()
must_hold('R11 seed cell with an extra field', f, 'fde.20261006.H_FDE')

# --- two of three: seed 20261007 failed its usability gate (walk_t1_r9q 'fail07')
two, _ = inject(base_files(SRC2, JRN2))
kind, out, seen = attempt(dict(two))
check('A4 two of three accepted', kind == 'ok', '' if kind == 'ok' else out)
if kind == 'ok':
    g = json.loads(out)['groups']
    rs = g['restricted_summary']
    check('A4 passing and status', rs['passing'] == [20261006, 20261008] and rs['status'] == 'joint',
          '%s %s' % (rs['passing'], rs['status']))
    check('A4 gates for all three', [q['passed'] for q in rs['gates']] == [True, False, True])
    check('A4 weight6 groups = passing + joint', sorted(rs['weight6']) == ['20261006', '20261008', 'joint'])
    check('A4 failing seed summary and controls not exported',
          g['summary']['20261007'] is None and g['controls']['20261007'] is None and
          g['summary']['20261006'] is not None and g['controls']['20261008'] is not None)
    e = g['endpoint']
    check('A4 failing seed endpoint: no cells exported',
          e['20261007'] == {'status': 'complete', 'gate': 'failed', 'exported': False}, str(e['20261007']))
    check('A4 passing seeds endpoint cells', all(set(e[s]['cells']) == set(x.FDE) for s in ('20261006', '20261008')))
    check('A4 pooled endpoint block with the two-of-three label',
          e['joint']['status'] == 'complete' and e['joint']['passing'] == [20261006, 20261008] and
          e['joint']['label'] == x.TWO_LABEL and set(e['joint']['pooled']) == set(x.FDE))
    text = out.decode('ascii')
    check('A4 no window id, replicate, flag or eligible key', all(w not in text for w in
          ('fixture', 'replicates', 'N6_abstain', 'S_eligible', 'H_eligible', 'actions')))
    check('A4 projection status', g['projection']['status'] == 'complete', g['projection']['status'])

f = dict(two)
rec = json.loads(f['journal/primary'])
rec['body']['passing'] = [20261006, 20261007, 20261008]
f['journal/primary'] = json.dumps(rec, ensure_ascii=False, sort_keys=True).encode()
must_hold('R12 main table claims three passing seeds, rows for two', f, 'primary')

f = dict(two)
d = json.loads(f['restricted/20261007/seed.json'])
d['gate']['pass'] = True
f['restricted/20261007/seed.json'] = json.dumps(d, sort_keys=True).encode()
j = json.loads(f['restricted/joint.json'])
j['receipts']['20261007'] = hashlib.sha256(f['restricted/20261007/seed.json']).hexdigest()
f['restricted/joint.json'] = json.dumps(j, sort_keys=True).encode()
must_hold('R13 failing seed record says passed (receipt re-pinned)', f, '20261007.identity')

f = dict(two)
d = json.loads(f['restricted/endpoint_aggregates/20261007.json'])
d['gate'] = 'passed'
f['restricted/endpoint_aggregates/20261007.json'] = json.dumps(d).encode()
must_hold('R14 failing seed endpoint record says passed', f, 'fde.20261007')

f = dict(two)
d = json.loads(f['restricted/endpoint_aggregates/joint.json'])
d['label'] = None
f['restricted/endpoint_aggregates/joint.json'] = json.dumps(d).encode()
must_hold('R15 endpoint joint of two passers without the two-of-three label', f, 'fde.joint')

bad = [n for n, ok in results if not ok]
print('ndpx sha256 %s | checks %d | failed %d' % (sys.argv[1], len(results), len(bad)))
print('RESULT:', 'PASS' if not bad else 'FAIL')
sys.exit(1 if bad else 0)
