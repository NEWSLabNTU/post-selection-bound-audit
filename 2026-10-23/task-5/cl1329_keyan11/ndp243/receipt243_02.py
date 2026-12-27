# -*- coding: utf-8 -*-
"""Research 11 (coordination), CL1329. Receipt table of the four finished NDPNet zero-amplitude
groups on 243, computed from ONE read-only record of the two job logs (job_N1.log, job_N2_06.log).
Reads no run folder, no check record, no per-row file, no ledger. Only aggregates that the
original runner printed are used; what the logs do not hold is written as 'not in the logs'.
Version 02: version 01 was given a record whose SHARD_RC lines were cut (read243_logs_01.sh) and
stopped at the first of them; this one takes the record of read243_logs_02.sh. Program text unchanged.
Usage: python -B receipt243_02.py <stdout.txt of the ssh record> <out.txt (new)>
"""
import hashlib, json, re, sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
L = raw.decode('utf-8').splitlines()
CHECK_SHA = '8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4'   # check_zero.py, PC copy
O = ['source %s sha256 %s' % (src.name, hashlib.sha256(raw).hexdigest())]
logs = {}
cur = None
for l in L:
    if l.startswith('#### '):
        cur = l[5:]; logs[cur] = dict(lines=[], sha=None, n=None); continue
    if cur is None: continue
    m = re.match(r'^([0-9a-f]{64})  (job_\S+)$', l)
    if m: logs[cur]['sha'] = m.group(1); continue
    m = re.match(r'^(\d+) (job_\S+)$', l)
    if m: logs[cur]['n'] = int(m.group(1)); continue
    m = re.match(r'^(\d+):(\S+) (\S+) (.*)$', l)
    if m: logs[cur]['lines'].append((int(m.group(1)), m.group(2), m.group(3), m.group(4)))

GROUPS = {}
for name, g in logs.items():
    O.append('log %s sha256 %s lines %s' % (name, g['sha'], g['n']))
    for no, t, ev, rest in g['lines']:
        if ev == 'JOB_START':
            O.append('  line %d %s JOB_START %s' % (no, t, rest))
        if ev == 'JOB_END':
            O.append('  line %d %s JOB_END %s' % (no, t, rest))
        if ev in ('SHARD_RC', 'SHARD_CHECK', 'GATE_R_HIT'):
            tag, rest2 = rest.split(' ', 1)
            m = re.match(r'^(N[12])_(\d{8})_s(\d\d)_(\d{8}T\d{6})_a(\d+)$', tag)
            key = (m.group(1), int(m.group(2)))
            G = GROUPS.setdefault(key, dict(log=name, rc={}, check={}, hit={}, total=None, done=None, session=set(), attempts=set()))
            G['session'].add(m.group(4)); G['attempts'].add(int(m.group(5)))
            s = int(m.group(3))
            if ev == 'SHARD_RC':
                mm = re.match(r'^rc=(-?\d+) minutes (\S+) N0_RESULT (\{.*\})$', rest2)
                G['rc'].setdefault(s, []).append((no, int(mm.group(1)), float(mm.group(2)), json.loads(mm.group(3))))
            elif ev == 'SHARD_CHECK':
                mm = re.match(r'^rc=(-?\d+) CHECK_ZERO (\{.*\})$', rest2)
                G['check'].setdefault(s, []).append((no, int(mm.group(1)), json.loads(mm.group(2))))
            else:
                G['hit'][s] = (no, rest2)
        if ev == 'SEED_TOTAL':
            mm = re.match(r'^total_(N[12])_(\d{8})_(\S+) rc=(-?\d+) TOTAL_ZERO (\{.*\})$', rest)
            GROUPS[(mm.group(1), int(mm.group(2)))]['total'] = (no, t, int(mm.group(4)), json.loads(mm.group(5)))
        if ev == 'SEED_DONE':
            p, s = rest.split()
            GROUPS[(p, int(s))]['done'] = (no, t)

bad = 0
for key in sorted(GROUPS):
    G = GROUPS[key]; p, seed = key
    O.append('')
    O.append('#### %s %d (%s)' % (p, seed, G['log']))
    ck = {s: v for s, v in G['check'].items()}
    one = all(len(G['rc'].get(s, [])) == 1 and len(ck.get(s, [])) == 1 for s in range(48)) and set(G['rc']) == set(ck) == set(range(48))
    C = {s: ck[s][0][2] for s in sorted(ck)}
    R = {s: G['rc'][s][0][3]['%s_0' % p] for s in sorted(G['rc'])}
    no_t, t_t, rc_t, T = G['total']
    tests = [
        ('48 shards, each with one SHARD_RC and one SHARD_CHECK line', one),
        ('attempt numbers %s, sessions %s' % (sorted(G['attempts']), sorted(G['session'])), G['attempts'] == {1} and len(G['session']) == 1),
        ('every forward process rc 0', all(v[0][1] == 0 for v in G['rc'].values())),
        ('every shard check rc 0 and exit 0', all(v[0][1] == 0 and v[0][2]['exit'] == 0 for v in ck.values())),
        ('keys_failed 0, identity_failed and values_failed empty in every shard', all(c['keys_failed'] == 0 and c['identity_failed'] == [] and c['values_failed'] == [] for c in C.values())),
        ('rows equal expected_rows in every shard', all(c['rows'] == c['expected_rows'] for c in C.values())),
        ('seven negative controls fail as required in every shard', all(len(c['negatives']) == 7 and set(c['negatives'].values()) == {'fails as required'} for c in C.values())),
        ('checker digest in every shard equals check_zero.py on the PC (8531edf9)', all(c['script_sha256'] == CHECK_SHA for c in C.values())),
        ('database digest, rows and bytes of the forward line equal those of the check line', all(R[s]['sha256'] == C[s]['file_sha256'] and R[s]['rows'] == C[s]['rows'] and R[s]['sqlite_bytes'] == C[s]['file_bytes'] for s in C)),
        ('landed_rows 0 in every shard (zero amplitude)', all(R[s]['landed_rows'] == 0 for s in R)),
        ('seed total rc 0, exit 0, bad empty, 48 shards', rc_t == 0 and T['exit'] == 0 and T['bad'] == [] and T['shards'] == 48),
        ('sum of shard rows %d equals total rows %d' % (sum(c['rows'] for c in C.values()), T['rows']), sum(c['rows'] for c in C.values()) == T['rows']),
        ('shard sums of the gate counts equal the totals', all(sum(c['gate'][k] for c in C.values()) == T[k] for k in ('over_1e3_rows', 'over_1e4_rows', 'over_1e3_rows_first30', 'top_differs_rows'))),
        ('largest shard readings equal the totals', all(max(c['gate'][k] for c in C.values()) == T[k] for k in ('max_m', 'max_m_first30', 'max_score'))),
        ('sum of failing windows per shard %d equals distinct failing windows of the total %d' % (sum(c['gate']['failing_windows'] for c in C.values()), len(T['failing_windows'])),
         sum(c['gate']['failing_windows'] for c in C.values()) == len(set(T['failing_windows'])) == len(T['failing_windows'])),
        ('GATE_R_HIT lines are exactly the shards with a failing window', set(G['hit']) == {s for s, c in C.items() if c['gate']['failing_windows']}),
    ]
    for text, ok in tests:
        bad += not ok
        O.append(('ok   ' if ok else 'FAIL ') + text)
    O.append('windows listed in the shards %d; windows with rows %d; rows %d; SEED_TOTAL line %d at %s; SEED_DONE line %s' % (
        sum(c['windows'] for c in C.values()), T['windows_with_rows'], T['rows'], no_t, t_t, G['done']))
    O.append('rows counted equal in value by the checker (d60 == 0, score difference == 0, same first choice): %d of %d' % (sum(c['bitwise_equal'] for c in C.values()), T['rows']))
    O.append('gate reading: over 1e-4 m %d rows, over 1e-3 m %d rows (first 30 frames %d), first choice differs %d rows, failing windows %d' % (
        T['over_1e4_rows'], T['over_1e3_rows'], T['over_1e3_rows_first30'], T['top_differs_rows'], len(T['failing_windows'])))
    O.append('largest: 60 frames %.6f mm, first 30 frames %.6f mm, score %.3e; quantiles 60 frames (mm) %s' % (
        T['max_m'] * 1000, T['max_m_first30'] * 1000, T['max_score'], {k: round(v * 1000, 6) for k, v in T['quantiles_m'].items()}))
    O.append('forward minutes: sum %.1f, shortest %.1f, longest %.1f' % (sum(v[0][2] for v in G['rc'].values()), min(v[0][2] for v in G['rc'].values()), max(v[0][2] for v in G['rc'].values())))
    flips = over = both_min = both_max = 0
    for s, c in C.items():
        g = c['gate']
        if not g['failing_windows']: continue
        o, t, w = g['over_1e3_rows'], g['top_differs_rows'], g['failing_windows']
        # windows with an over-line row: between 1 and o when o > 0; same for first-choice rows.
        # exact when the row count of a kind is 1, or when the shard has one failing window.
        wo = (1 if o else 0) if (o <= 1 or w == 1) else None
        wt = (1 if t else 0) if (t <= 1 or w == 1) else None
        exact = wo is not None and wt is not None
        ov = (wo + wt - w) if exact else None
        O.append('  s%02d log line %d: over 1e-3 m %d rows, first choice differs %d rows, failing windows %d, over 1e-4 m %d rows, largest 60 %.6f mm, first 30 %.6f mm, score %.3e | windows with an over-line row %s, with a first-choice change %s, with both %s' % (
            s, ck[s][0][0], o, t, w, g['over_1e4_rows'], g['max_m'] * 1000, g['max_m_first30'] * 1000, g['max_score'], wo, wt, ov))
        if exact: over += wo; flips += wt; both_min += ov; both_max += ov
        else: both_min = None
    if both_min is not None:
        O.append('deduced from the shard counts (each window is in one shard, total_zero.py line 9 with bad empty): windows with a first-choice change %d, windows with a row over 1e-3 m %d, windows with both %d; distinct failing windows of the total %d' % (flips, over, both_max, len(T['failing_windows'])))
        ok = flips + over - both_max == len(T['failing_windows'])
        bad += not ok
        O.append(('ok   ' if ok else 'FAIL ') + 'the deduced window counts add up to the distinct failing windows of the total')
    else:
        O.append('window split of the two kinds: not exact from the shard counts')
    O.append('not in the logs: rows of each failing window, which rows changed, score gaps of the first two modes, weight digest, entry digest as loaded, production order of the rows')
O.append('')
O.append('checks failed %d' % bad)
with out.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(O) + '\n')
print('\n'.join(O))
sys.exit(1 if bad else 0)
