# -*- coding: utf-8 -*-
"""The seal and section-6 acceptance of one seed, against criteria fixed before seed 08's seal is read.  Offline.

usage: check_seal.py SEED DIR [--self-test]     DIR = records/review_seal_... made by fetch_seal.py
SEED 20261007 = rehearsal on the stored wave-1 seal: expected receipts are the archived wave-1 ones (gates_wave1/ lines of
records/review_binding_now/RAW.txt and the local wave-1 copies); the wave-2-only items (launcher guard over the seal,
CHAIN_ENDED, chain done, the ten partition reviews) are replaced by the stated rehearsal forms.
--self-test: all checks must pass on DIR, then each listed mutation of the raw text must make at least one check differ.
Expected values are read from files, never typed in.  Exit 1 on any difference.
"""
import ast
import base64
import datetime
import gzip
import hashlib
import json
import pathlib
import re
import sys

if len(sys.argv) not in (3, 4) or sys.argv[1] not in ('20261007', '20261008') or \
        (len(sys.argv) == 4 and sys.argv[3] != '--self-test'):
    sys.exit('usage')
SEED, DIRNAME = sys.argv[1], sys.argv[2]
SELF_TEST = len(sys.argv) == 4
REHEARSE = SEED == '20261007'
W = pathlib.Path(__file__).resolve().parent.parent
R, C = W / 'records', W.parent
F1 = C / 'wave1' / 'fetched' / 'final' / 'gates'
T = '/home/thsxw/cl131/cl308_womd_noise_w1'
GP = 'gates_wave1/' if REHEARSE else 'gates/'
CEST = datetime.timezone(datetime.timedelta(hours=8))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def flat(x, at=''):
    if isinstance(x, dict) and x:
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, at + '/' + str(k)).items()}
    if isinstance(x, list) and x:
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, '%s/%d' % (at, i)).items()}
    return {at: x}


# ------------------------------------------------------------------ expected-value sources (files only)
def literals(path, names):
    tree = ast.parse(path.read_text(encoding='utf-8'))
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in names:
            out[node.targets[0].id] = ast.literal_eval(node.value)
    return out


MW2 = dict((n, d) for d, n in (x.split(None, 1) for x in
           (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
COMMON = C / 'wave2_plan' / 'proposed' / 'cl308_common.py'
L = literals(COMMON, {'EXPECT', 'LEDGER_SHA', 'CHECKPOINT', 'WINDOWS_SHA', 'AMPS', 'SEEDS'})
PARTS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(len(L['AMPS'][m]))]
BIND_RAW = (R / 'review_binding_now' / 'RAW.txt').read_bytes()
BIND = dict(x.split(' ', 2)[1:3] for x in BIND_RAW.decode('utf-8').replace('\r', '').splitlines()
            if re.match(r'D \S+ [0-9a-f]{64}$', x))
ARCH = json.loads((R / 'ARCHIVE_WAVE1.json').read_text(encoding='utf-8'))
if REHEARSE:
    LOCAL = {'GATE_R_%s.json' % SEED: F1 / ('GATE_R_%s.json' % SEED), 'GATE_V_%s.json' % SEED: F1 / ('GATE_V_%s.json' % SEED),
             'CODE_PIN.json': F1 / 'CODE_PIN.json', 'SEED_SEAL_%s.json' % SEED: F1 / ('SEED_SEAL_%s.json' % SEED),
             'ACCEPT_%s.json' % SEED: F1 / ('ACCEPT_%s.json' % SEED)}
else:
    LOCAL = {'GATE_R_%s.json' % SEED: R / 'review_r_20261008' / 'GATE_R_20261008.json',
             'GATE_V_%s.json' % SEED: R / 'review_w2a_close' / 'GATE_V_20261008.json',
             'CODE_PIN.json': R / 'review_w2a_close' / 'CODE_PIN.json'}
PIN = json.loads(LOCAL['CODE_PIN.json'].read_text(encoding='utf-8'))
REVIEWED = {}
if not REHEARSE:
    for m, a in PARTS:
        p = R / ('PARTITION_REVIEW_%s_%d_CHECK_OUTPUT.txt' % (m, a))
        t = p.read_text(encoding='utf-8', errors='replace') if p.exists() else ''
        REVIEWED['%s/a%d' % (m, a)] = {
            'summary': re.findall(r'^checks (\d+), different (\d+)$', t, re.M),
            'meta': dict((n, (d, int(b))) for n, d, b in
                         re.findall(r'^metadata to hold against the seal manifest: (\S+) ([0-9a-f]{64}) (\d+)$', t, re.M))}
GATES = ['ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_' + SEED, 'V_' + SEED]
RECS = ['SEED_SEAL_%s.json' % SEED, 'ACCEPT_%s.json' % SEED, 'SEED_MANIFEST_%s.jsonl' % SEED, 'CODE_PIN.json',
        'IDENTITY_MAP.jsonl'] + ['GATE_%s.json' % n for n in GATES]
CTL = ['HEADER.json', 'INDEX.jsonl', 'LAUNCHES.jsonl', 'RUNS.jsonl']
def P(s):
    """'2026-11-22T10:31:37+0800', '...T07:52:32,185330387+08:00', '...T05:04:27.027+0800' -> aware datetime."""
    m = re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:[.,]\d+)?([+-])(\d\d):?(\d\d)', s or '')
    if not m:
        return None
    off = datetime.timedelta(hours=int(m.group(3)), minutes=int(m.group(4))) * (1 if m.group(2) == '+' else -1)
    return datetime.datetime.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone(off))


def run(raw):
    results = []

    def check(name, got, want):
        ok = got == want
        results.append(ok)
        g, w = flat(got), flat(want)
        print('%s %s: %d items compared' % ('PASS' if ok else 'DIFFERENT', name, len(set(g) | set(w))))
        if not ok:
            for k in sorted(set(g) | set(w)):
                if g.get(k, '<absent>') != w.get(k, '<absent>'):
                    print('    item', k or '.', 'got', repr(g.get(k, '<absent>')), 'want', repr(w.get(k, '<absent>')))

    def field(key):
        return [x[len(key) + 1:] for x in raw.split('\n') if x.startswith(key + ' ')]

    def one(key, default=None):
        v = field(key)
        return v[0] if len(v) == 1 else default

    def b64json(name):
        v = [x.split(' ', 1)[1] for x in field('B64') if x.split(' ', 1)[0] == name]
        if len(v) != 1:
            return None, None
        try:
            b = base64.b64decode(v[0], validate=True)
            return b, json.loads(b.decode('utf-8'))
        except Exception as e:
            print('    decode error', name, repr(e)[:120])
            return None, None

    rec = {}
    for x in field('REC'):
        p = x.split(' ')
        rec[p[0]] = None if p[1] == 'absent' else {'sha': p[1], 'bytes': int(p[2]), 'mtime': int(p[3])}
    again = {}
    for x in field('REC_AGAIN'):
        p = x.split(' ')
        again[p[0]] = None if p[1] == 'absent' else {'sha': p[1], 'bytes': int(p[2])}
    gsha = lambda n: (rec.get(n) or {}).get('sha')

    # P: preconditions and code
    check('P1 seal and acceptance rc', [one('RC seal_%s' % SEED), one('RC accept_%s' % SEED)], ['0', '0'])
    ep = {}
    for x in field('EPOCH'):
        st, e, v = x.split(' ')
        ep[(st, e)] = None if v == 'absent' else float(v)
    check('P1 start and end epochs present', sorted(k for k, v in ep.items() if v is not None),
          sorted((n + '_' + SEED, e) for n in ('seal', 'accept') for e in ('start', 'end')))
    check('P1 stages.log: one start, one end rc=0 each',
          [one('STAGE_COUNT seal_%s' % SEED, '').split(' ')[:2], one('STAGE_COUNT accept_%s' % SEED, '').split(' ')[:2]],
          [['1', '1'], ['1', '1']])
    try:
        order = ep[('seal_' + SEED, 'start')] < ep[('seal_' + SEED, 'end')] <= ep[('accept_' + SEED, 'start')] \
            < ep[('accept_' + SEED, 'end')]
    except (KeyError, TypeError):
        order = None
    check('P1 seal start < seal end <= accept start < accept end', order, True)
    check('P2 no STOP / YIELD, hold record absent', [one('STOPS'), one('HOLD')], ['0', 'absent'])
    code = dict((n, d) for d, n in (x.split(None, 1) for x in field('CODE')))
    check('P3 code on 241 now = manifest_w2', code, MW2)
    check('P4 analysed common = manifest_w2 common', sha(COMMON.read_bytes()), MW2.get('cl308_common.py'))
    check('P4 seed slot present', [SEED in L['SEEDS'], SEED in L['LEDGER_SHA'], SEED in L['CHECKPOINT']], [True] * 3)

    # S1: transfers
    sb, seal = b64json('SEED_SEAL_%s.json' % SEED)
    ab, acc = b64json('ACCEPT_%s.json' % SEED)
    check('S1 receipts sent (fail_samples empty in both)',
          [one('EMPTY_FAILS SEED_SEAL_%s.json' % SEED), one('EMPTY_FAILS ACCEPT_%s.json' % SEED), sb is not None,
           ab is not None], ['1', '1', True, True])
    seal, acc = seal or {}, acc or {}
    for n, b in (('SEED_SEAL_%s.json' % SEED, sb), ('ACCEPT_%s.json' % SEED, ab)):
        r = rec.get(n) or {}
        check('S1 %s transferred = digest and size on 241' % n,
              [sha(b) if b else None, len(b) if b else None], [r.get('sha'), r.get('bytes')])
    for n in RECS[:3]:
        r = rec.get(n) or {}
        check('S1 %s unchanged during the reading' % n, again.get(n), {'sha': r.get('sha'), 'bytes': r.get('bytes')})
    if REHEARSE:
        for n in RECS[:3]:
            check('S1 rehearsal: %s = archived digest' % n, gsha(n), BIND.get(GP + n))
        for n in RECS[:2]:
            check('S1 rehearsal: %s = local wave-1 copy' % n, gsha(n), sha(LOCAL[n].read_bytes()))

    # S2: seal pass fields
    want_keys = sorted('%s|%s|%d' % (SEED, m, a) for m, a in PARTS)
    parts = seal.get('partitions') or {}
    check('S2 seal identity and pass fields',
          [seal.get(k) for k in ('seed', 'passed', 'stub', 'truth_read', 'fail_samples')], [SEED, True, False, False, []])
    check('S2 seal partition keys', sorted(parts), want_keys)
    check('S2 every partition 0 failures', sorted(set(v.get('failures') for v in parts.values())), [0])

    # S3: manifest link
    ms = gsha('SEED_MANIFEST_%s.jsonl' % SEED)
    logres = [json.loads(x) for x in field('SEAL_LOG_RESULT')]
    check('S3 manifest digest: 241 = seal = acceptance = seal log, non-null',
          [ms is not None, seal.get('manifest_sha256'), acc.get('manifest_sha256'),
           logres[0].get('manifest_sha256') if len(logres) == 1 else None], [True, ms, ms, ms])
    check('S3 seal names the gates manifest path', seal.get('manifest'), '%s/work/gates/SEED_MANIFEST_%s.jsonl' % (T, SEED))

    # S4: manifest structure from counts
    lines = int(one('MAN_LINES', '-1'))
    kinds = dict((k, int(v)) for k, v in (x.split(' ') for x in field('MAN_KIND')))
    shard_files = sum((v.get('counts') or {}).get('files', 0) for v in parts.values())
    check('S4 manifest lines = seal files = acceptance files_listed', [lines, lines], [seal.get('files'), acc.get('files_listed')])
    check('S4 manifest bytes = seal bytes', int(one('MAN_BYTES', '-1')), seal.get('bytes'))
    check('S4 manifest kinds', kinds, dict({k: len(PARTS) for k in CTL}, shard=shard_files))
    check('S4 every line has one kind; last byte newline; prefix; sorted; distinct paths',
          [one('MAN_KIND_LINES'), one('MAN_LAST_BYTE'), one('MAN_BAD_PREFIX'), one('MAN_SORTED_RC'), one('MAN_DISTINCT_PATHS')],
          [str(lines), '\\n', '0', '0', str(lines)])
    mp = dict((x.split(' ', 1)[0], [int(v) for v in x.split(' ')[1:]]) for x in field('MAN_PART'))
    check('S4 per partition: shard lines, rows, bytes = seal counts', mp,
          dict(('%s/a%d' % (m, a), [((parts.get('%s|%s|%d' % (SEED, m, a)) or {}).get('counts') or {}).get(k)
                                    for k in ('files', 'rows', 'bytes')]) for m, a in PARTS))

    # S5: partition totals against EXPECT
    E = L['EXPECT']
    want = {}
    for m, a in PARTS:
        if m == 'N2':
            want['%s|%s|%d' % (SEED, m, a)] = {'files': E['windows'], 'rows': E['n2_actions']}
        else:
            want['%s|%s|%d' % (SEED, m, a)] = {'files': E['windows'] - E['zero_draw_windows'], 'rows': E['sum_kL'],
                                              'zero_count': E['zero_draw_windows']}
    check('S5 partition files, rows, zero counts = EXPECT',
          dict((k, dict((f, c) for f, c in (v.get('counts') or {}).items() if f != 'bytes')) for k, v in parts.items()), want)

    # S6-S9: bindings
    rs = seal.get('gate_receipts_sha256') or {}
    check('S6 seal gate receipts = files on 241 now', rs, dict((n, gsha('GATE_%s.json' % n)) for n in GATES))
    check('S6 seal gate receipts = binding record (%s)' % GP, rs, dict((n, BIND.get('%sGATE_%s.json' % (GP, n))) for n in GATES))
    check('S6 no receipt null', sorted(n for n in GATES if not rs.get(n)), [])
    check('S6 each receipt passed (top-level line)', dict(x.split(' ') for x in field('PASSED_LINE')),
          dict(('GATE_' + n, '1') for n in GATES))
    for n in ('GATE_R_%s.json' % SEED, 'GATE_V_%s.json' % SEED):
        check('S6 %s: local copy = binding record' % n, sha(LOCAL[n].read_bytes()), BIND.get(GP + n))
    pr = PIN.get('gate_receipts') or {}
    check('S6 receipts the pin also binds = seal', dict((n, pr[n]) for n in GATES if n in pr),
          dict((n, rs.get(n)) for n in GATES if n in pr))
    moved = ARCH['moved_to_gates_wave1_moved']
    check('S6 ROSTER, K, PSEUDOTRUTH are this wave\'s',
          [rs.get(n) == moved['GATE_%s.json' % n] for n in ('ROSTER', 'K', 'PSEUDOTRUTH')], [REHEARSE] * 3)
    check('S7 code pin: seal = 241 = binding record = local reviewed pin',
          [seal.get('code_pin_sha256'), gsha('CODE_PIN.json'), BIND.get(GP + 'CODE_PIN.json')],
          [sha(LOCAL['CODE_PIN.json'].read_bytes())] * 3)
    check('S7 pin binds this seed', SEED in ((PIN.get('config') or {}).get('binds') or {}) if not REHEARSE else True, True)
    check('S7 pin is this wave\'s', seal.get('code_pin_sha256') == moved['CODE_PIN.json'], REHEARSE)
    check('S8 identity map: seal = 241 = binding record, non-null',
          [seal.get('identity_map_sha256') is not None, seal.get('identity_map_sha256'), BIND.get(GP + 'IDENTITY_MAP.jsonl')],
          [True, gsha('IDENTITY_MAP.jsonl'), gsha('IDENTITY_MAP.jsonl')])
    check('S8 identity map is this wave\'s', seal.get('identity_map_sha256') == moved['IDENTITY_MAP.jsonl'], REHEARSE)
    check('S9 seal constants = analysed common',
          [seal.get('checkpoint'), seal.get('formal_ledger'), seal.get('cache_windows_sha256')],
          [L['CHECKPOINT'].get(SEED), L['LEDGER_SHA'].get(SEED), L['WINDOWS_SHA']])

    # S10: seal log
    check('S10 seal log: no STOP or traceback, one start (stub False)', [one('SEAL_LOG_BAD'), one('SEAL_LOG_START')], ['0', '1'])
    lp = []
    for x in field('SEAL_LOG_PART'):
        m_ = re.fullmatch(r'seal (\d+) (N1b?|N2) (\d): (\{[^}]*\}) failures (\d+)', x)
        lp.append([m_.group(1), m_.group(2), int(m_.group(3)), ast.literal_eval(m_.group(4)), int(m_.group(5))] if m_ else x)
    check('S10 seal log partition lines = seal counts, in order',
          lp, [[SEED, m, a, (parts.get('%s|%s|%d' % (SEED, m, a)) or {}).get('counts'), 0] for m, a in PARTS])
    check('S10 seal log result', logres, [{'seal': SEED, 'passed': True, 'files': seal.get('files'), 'manifest_sha256': ms}])
    def h5(key, argv):
        return [{k: v for k, v in json.loads(x).items() if k not in ('pid', 'time')} for x in field(key)]
    zero = lambda argv: [{'argv': argv, 'h5_open_refused': 0, 'h5py_file_calls': 0, 'h5py_imported': False}]
    check('S10 seal log H5GUARD line', h5('SEAL_LOG_H5', None), zero(['seal', '--seed', SEED]))

    # A1-A3: acceptance
    check('A1 acceptance identity and pass fields',
          [acc.get(k) for k in ('seed', 'consumer', 'passed', 'failures', 'fail_samples', 'stub', 'truth_read')],
          [SEED, 'cl308_consumer.accept', True, 0, [], False, False])
    ap = acc.get('partitions') or {}
    wa = {}
    for m, a in PARTS:
        c = (parts.get('%s|%s|%d' % (SEED, m, a)) or {}).get('counts') or {}
        if m == 'N2':
            wa['%s|%d' % (m, a)] = {'files': c.get('files'), 'rows': c.get('rows'), 'kind_0': E['windows'],
                                    'kind_1': E['sum_k'], 'kind_2': E['sum_kL']}
        else:
            wa['%s|%d' % (m, a)] = {'files': c.get('files'), 'rows': c.get('rows'), 'zero_count_support': c.get('zero_count'),
                                    'aligned_rows': E['aligned_rows'], 'aligned_windows': E['L_ge_32']}
    check('A1 acceptance partitions = seal counts and EXPECT', ap, wa)
    check('A1 N2 kinds add up to rows', [v.get('kind_0', 0) + v.get('kind_1', 0) + v.get('kind_2', 0) == v.get('rows')
                                        for k, v in sorted(ap.items()) if k.startswith('N2|')], [True] * 2)
    check('A3 acceptance log: no STOP or traceback, one start (stub False)',
          [one('ACCEPT_LOG_BAD'), one('ACCEPT_LOG_START')], ['0', '1'])
    check('A3 acceptance log result', [json.loads(x) for x in field('ACCEPT_LOG_RESULT')], [{'accept': SEED, 'passed': True}])
    check('A3 acceptance log H5GUARD line', h5('ACCEPT_LOG_H5', None), zero(['accept', '--seed', SEED]))

    # A2: the acceptance follows this seal
    try:
        t_seal_m = datetime.datetime.fromtimestamp(rec['SEED_SEAL_%s.json' % SEED]['mtime'], CEST)
        t = [P(seal.get('started')), P(seal.get('written')), t_seal_m, P(one('ACCEPT_LOG_START_TIME')),
             P(acc.get('checked')), P(acc.get('written'))]
        chain = t[0] <= t[1] and t[1] <= t[3] <= t[4] <= t[5]
        if not REHEARSE:      # rehearsal: gates_wave1 holds archived copies, whose file times are the copy's
            chain = chain and t[1] <= t_seal_m + datetime.timedelta(seconds=1)
    except Exception as e:
        print('    time parse error', repr(e)[:120])
        chain = None
    check('A2 seal started <= seal written (<= file time) <= acceptance start <= checked <= written', chain, True)
    names = ('IDENTITY_MAP.jsonl', 'CODE_PIN.json', 'GATE_R_%s.json' % SEED, 'GATE_V_%s.json' % SEED)
    if REHEARSE:
        print('NOT IN REHEARSAL A2 file times of identity map, pin, R, V (archived copies in gates_wave1)')
    else:
        try:
            st0 = P(seal.get('started')).timestamp()
            before = dict((n, rec[n]['mtime'] < st0) for n in names)
        except Exception:
            before = None
        check('A2 identity map, pin, R, V last written before the seal started', before, dict((n, True) for n in names))
    pos = [int(x) for x in (one('H5_POS_LINES') or '').split()]
    hs = [int(x.split(':', 1)[0]) for x in field('H5_SEAL')]
    ha = [int(x.split(':', 1)[0]) for x in field('H5_ACCEPT')]
    check('H5GUARD: 10 positive lines, then one seal line, then one acceptance line',
          [len(pos), len(hs), len(ha), bool(pos and hs and ha and max(pos) < hs[0] < ha[0])], [len(PARTS), 1, 1, True])
    check('G1 H5GUARD seal and acceptance lines zero',
          [{k: v for k, v in json.loads(x.split(':', 1)[1]).items() if k not in ('pid', 'time')}
           for x in field('H5_SEAL') + field('H5_ACCEPT')], zero(['seal', '--seed', SEED]) + zero(['accept', '--seed', SEED]))
    check('G1 all H5GUARD lines zero', (one('H5_ALL') or ' x').split(' ')[1], '0')

    # A4: metadata files the acceptance did not hash, three ways
    mc, dc = {}, {}
    for x in field('MAN_CTL'):
        p, k, d, b = x.split(' ')
        mc.setdefault(p, {})[k] = [d, int(b)]
    for x in field('DATA_CTL'):
        p = x.split(' ')
        dc.setdefault(p[0], {})[p[1]] = None if p[2] == 'absent' else [p[2], int(p[3])]
    check('A4 manifest metadata lines = files on 241 now (40)', mc, dc)
    check('A4 40 metadata entries', sum(len(v) for v in mc.values()), 4 * len(PARTS))
    if not REHEARSE:
        check('A4 manifest metadata = partition reviews', mc,
              dict((p, dict((k, list(v)) for k, v in r['meta'].items())) for p, r in REVIEWED.items()))
        check('V2 all ten partition reviews 0 different', dict((p, r['summary']) for p, r in REVIEWED.items()),
              dict((p, [(r['summary'][0][0] if r['summary'] else '?', '0')]) for p, r in REVIEWED.items()))

    # G2: monitor, guard, chain end
    mon = dict((x.split(' ')[0], x.split(' ')[1:]) for x in field('MONITOR'))
    check('G2 monitor lines present for both stages, none with reasons',
          dict((k, [int(v[0]) > 0, v[0] == v[1]]) for k, v in mon.items()),
          {'seal_' + SEED: [True, True], 'accept_' + SEED: [True, True]})
    try:
        ev = [json.loads(x) for x in gzip.decompress(base64.b64decode(one('GUARD_GZ'), validate=True)).decode().splitlines()]
    except Exception:
        ev = None
    if REHEARSE:          # wave-1 had no launcher: the parser is exercised on the last hour of wave-2 guard ticks
        now_ = P(one('NOW'))
        g0, g1 = now_ - datetime.timedelta(hours=1), now_ - datetime.timedelta(seconds=60)
    else:
        g0 = datetime.datetime.fromtimestamp(ep.get(('seal_' + SEED, 'start')) or 0, CEST)
        g1 = datetime.datetime.fromtimestamp(ep.get(('accept_' + SEED, 'end')) or 0, CEST)
    if ev is None:
        check('G2 guard log decoded', False, True)
    else:
        check('G2 guard: none unchecked since arming', sum(x['event'] == 'guard_not_checked' for x in ev), 0)
        ticks = [x for x in ev if x['event'] == 'guard' and g0 <= P(x['time'][:19] + '+08:00') <= g1]
        check('G2 guard: ticks in the interval, all clean', [len(ticks) > 0,
              sum(bool(x['cl417'] or x['h5_nonzero'] or x['stops']) for x in ticks)], [True, 0])
        pts = [g0] + [P(x['time'][:19] + '+08:00') for x in ticks] + [g1]
        check('G2 guard: largest gap at most 120 s', max((b - a).total_seconds() for a, b in zip(pts, pts[1:])) <= 120, True)
    check('G2 chain_W2B.out empty', one('CHAIN_OUT'), '0')
    if REHEARSE:
        check('G2 rehearsal: chain W2B running (one start, not done, not halted), launcher not ended',
              [one('CHAIN_W2B'), one('ENDED')], ['1 0 0', 'absent'])
    else:
        check('G2 chain W2B: one start, done once, never halted', one('CHAIN_W2B'), '1 1 0')
        en = one('ENDED')
        try:
            en = json.loads(en)
            en = {'rc': en.get('rc'), 'stops': en.get('stops'), 'after_accept': P(en.get('time')).timestamp() >=
                  (ep.get(('accept_' + SEED, 'end')) or 1e18) - 1}
        except Exception:
            pass
        check('G2 launcher CHAIN_ENDED: rc 0, no stops, after the acceptance', en,
              {'rc': 0, 'stops': [], 'after_accept': True})
    check('/home available at or above 10**12 B', int(one('HOME_AVAIL', '0')) >= 10 ** 12, True)
    return results


def main():
    raw0 = (R / DIRNAME / 'RAW.txt').read_bytes().decode('utf-8', 'replace').replace('\r', '')
    if not re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', raw0, re.M) or '=== end' not in raw0:
        sys.exit('STOP: the call did not complete')
    print('raw sha256', sha((R / DIRNAME / 'RAW.txt').read_bytes()))
    print('binding record sha256', sha(BIND_RAW), 'analysed common sha256', sha(COMMON.read_bytes()))
    res = run(raw0)
    print('checks %d, different %d' % (len(res), res.count(False)))
    if res.count(False):
        sys.exit(1)
    seal = json.loads(base64.b64decode([x for x in raw0.split('\n') if x.startswith('B64 SEED_SEAL_')][0].split(' ', 2)[2]))
    print('seal receipt sha256 (the binding the acceptance lacks):',
          [x for x in raw0.split('\n') if x.startswith('REC SEED_SEAL_')][0].split(' ')[2])
    print('values: seal %s to %s, %s s; files %s, bytes %s' % (seal['started'], seal['written'], seal['seconds'],
                                                              seal['files'], seal['bytes']))
    print('not compared: shard bytes and content (the seal and the acceptance each recomputed them; about 35 GB); '
          'identity-map rows; the CL250 ledger files and the checkpoint (copied constants; the acceptance hashed the '
          'ledger itself); code bytes at seal time (only now); STOP / YIELD between readings; monitor reasons text')
    if not SELF_TEST:
        return
    seal_line = [x for x in raw0.split('\n') if x.startswith('B64 SEED_SEAL_')][0]

    def with_seal(edit):
        name, b = seal_line.split(' ')[1], base64.b64decode(seal_line.split(' ', 2)[2])
        obj = json.loads(b)
        edit(obj)
        nb = (json.dumps(obj, indent=1, sort_keys=True) + '\n').encode('utf-8')
        out = raw0.replace(seal_line, 'B64 %s %s' % (name, base64.b64encode(nb).decode()))
        old = [x for x in raw0.split('\n') if x.startswith('REC %s ' % name)][0].split(' ')
        out = out.replace(' '.join(old), ' '.join(old[:2] + [sha(nb), str(len(nb))] + old[4:]))
        ag = [x for x in raw0.split('\n') if x.startswith('REC_AGAIN %s ' % name)][0]
        return out.replace(ag, 'REC_AGAIN %s %s %d' % (name, sha(nb), len(nb)))

    def sub(pattern, repl):
        return lambda t: re.sub(pattern, repl, t, count=1, flags=re.M)

    other = '20261006' if REHEARSE else '20261007'
    muts = [
        ('acceptance rc 2', sub(r'^(RC accept_\d+) 0$', r'\1 2')),
        ('a STOP file', sub(r'^STOPS 0$', 'STOPS 1')),
        ('hold record present', sub(r'^HOLD absent$', 'HOLD present')),
        ('one code digest changed', sub(r'^(CODE )([0-9a-f])', lambda m: m.group(1) + ('0' if m.group(2) != '0' else '1'))),
        ('V receipt digest changed', sub(r'^(REC GATE_V_\d+\.json )([0-9a-f])', lambda m: m.group(1) + ('0' if m.group(2) != '0' else '1'))),
        ('seal receipt not sent', sub(r'^B64 SEED_SEAL_.*$', 'EMPTY_FAILS_REMOVED')),
        ('seal changed during the reading', sub(r'^(REC_AGAIN SEED_SEAL_\S+ )([0-9a-f])', lambda m: m.group(1) + ('0' if m.group(2) != '0' else '1'))),
        ('a manifest partition count +1', sub(r'^(MAN_PART N1/a0 )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 1))),
        ('manifest not sorted', sub(r'^MAN_SORTED_RC 0$', 'MAN_SORTED_RC 1')),
        ('a metadata file on disk differs from the manifest', sub(r'^(DATA_CTL N2/a1 RUNS\.jsonl )([0-9a-f])', lambda m: m.group(1) + ('0' if m.group(2) != '0' else '1'))),
        ('seal log result passed false', sub(r'"passed": true', '"passed": false')),
        ('seal H5GUARD count 1', sub(r'^(H5_SEAL \d+:.*"h5py_file_calls": )0', r'\g<1>1')),
        ('a monitor line with reasons', sub(r'^(MONITOR seal_\d+ )(\d+) (\d+)$', lambda m: '%s%s %d' % (m.group(1), m.group(2), int(m.group(3)) - 1))),
        ('acceptance started before the seal ended', sub(r'^(EPOCH accept_\d+ start )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) - 10 ** 6))),
        ('seal: identity map digest null', lambda t: with_seal(lambda o: o.__setitem__('identity_map_sha256', None))),
        ('seal: R receipt of another seed', lambda t: with_seal(lambda o: o['gate_receipts_sha256'].__setitem__(
            'R_' + SEED, BIND.get('gates_wave1/GATE_R_%s.json' % other) or '0' * 64))),
        ('seal: pin of the other wave', lambda t: with_seal(lambda o: o.__setitem__(
            'code_pin_sha256', BIND['gates/CODE_PIN.json'] if REHEARSE else BIND['gates_wave1/CODE_PIN.json']))),
        ('seal: one partition failure', lambda t: with_seal(lambda o: o['partitions']['%s|N2|1' % SEED].__setitem__('failures', 1))),
        ('seal: stub true', lambda t: with_seal(lambda o: o.__setitem__('stub', True))),
        ('guard tick not clean', None if ev_absent(raw0) else
         lambda t: t.replace(one_line(t, 'GUARD_GZ'), 'GUARD_GZ ' + regz(t, lambda e: e.__setitem__('h5_nonzero', 1)))),
    ]
    missed = []
    for name, f in muts:
        if f is None:
            print('SELF-TEST skipped (no guard ticks):', name)
            continue
        print('--- mutation:', name)
        r = run(f(raw0))
        caught = r.count(False) > 0
        print('SELF-TEST %s: %s' % ('CAUGHT' if caught else 'MISSED', name))
        if not caught:
            missed.append(name)
    print('self-test mutations %d, missed %d %s' % (len(muts), len(missed), missed))
    if missed:
        sys.exit(1)


def one_line(t, key):
    return [x for x in t.split('\n') if x.startswith(key + ' ')][0]


def ev_absent(t):
    return not gzip.decompress(base64.b64decode(one_line(t, 'GUARD_GZ').split(' ', 1)[1])).strip()


def regz(t, edit):
    ev = [json.loads(x) for x in gzip.decompress(base64.b64decode(one_line(t, 'GUARD_GZ').split(' ', 1)[1])).decode().splitlines()]
    for e in ev:                                  # every tick, so the one inside the interval is hit
        if e['event'] == 'guard':
            edit(e)
    return base64.b64encode(gzip.compress('\n'.join(json.dumps(e) for e in ev).encode() + b'\n')).decode()


main()
