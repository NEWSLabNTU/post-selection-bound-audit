"""NDPNet S5 p01 content receipt (research 11, PC, 2026-12-22).  Successor of cl1330_keyan10/ndp/s5_staged/receipt_pc.py
(7f167f9c..., bound to the old package b6dfe63e... and to one closed record with 20 exit codes).

What changed, and only this:
  - identity: the p01 package (FILES.json 4ec1182a...), the p01 grant (its digest is the run context, 8e4d6043...)
    and the p01 attempt name;
  - end evidence: instead of one closed record with 20 exit codes, the three-lane end result that receive5.py
    (b11cd40f..., accepted by the coordinator 12-22) returns: three lanes with rc 0 and 36/36/35 groups, 20 buckets,
    107 groups, and the E9.json size and digest equal to lane C's seal.
The content checks from line `q=parse(blob)` on are the old ones, unchanged: 107 rows in the fixed plan order,
24 fault events, the two directed endpoints, the diagnostics, never a release.

No server access.  accept() reads only receive5.py (for its digest) and the ssh_log record receive5 reads.
"""
import hashlib
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
sys.path.insert(0, str(HOME.parent / 'nl04/code'))
from site_custody import pack, parse, token, need, sha, SEEDS

PACKAGE = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
GRANT = '8e4d6043b68000b2d742c8055b9a6189373711e3fe3fd0a5a4c1b6239075a9ac'
ATTEMPT = 'E9-S5-125705-p01'
RECEIVE5 = 'b11cd40f426367d07e5a60492a1151d8229129eca3ee5a0d9406f0f91863f014'
PLAN = '55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
GROUPS = dict(A=36, B=36, C=35)
END_KEYS = {'attempt', 'lanes', 'buckets', 'groups', 'e9_bytes', 'e9_sha256'}
LANE_KEYS = {'rc', 'groups', 'first_group_s', 'estimate_s', 'elapsed_s', 'cpu_s', 'peak_bytes', 'maxrss_kib'}
VIEWS = ('F0-29', 'F0-36-weight6')


def tup(x):
    need(type(x) is dict and tuple(x) == ('@tuple',) and type(x['@tuple']) is list)
    return tuple(x['@tuple'])


def items(x):
    need(type(x) is dict and tuple(x) == ('@pairs',) and type(x['@pairs']) is list)
    return x['@pairs']


def ended(end, blob):
    """The three-lane end result from receive5.verify, for exactly these E9 bytes."""
    need(type(end) is dict and set(end) == END_KEYS)
    need(end['attempt'] == ATTEMPT and end['buckets'] == 20 and end['groups'] == 107)
    need(type(end['lanes']) is dict and sorted(end['lanes']) == sorted(GROUPS))
    for L, x in end['lanes'].items():
        need(type(x) is dict and set(x) == LANE_KEYS)
        need(type(x['rc']) is int and x['rc'] == 0 and x['groups'] == GROUPS[L])
        need(type(x['cpu_s']) in (int, float) and x['cpu_s'] > 0)
    need(sum(x['groups'] for x in end['lanes'].values()) == 107)
    need(end['e9_bytes'] == len(blob) and token(end['e9_sha256']) == sha(blob))


def project(blob, end, *, closed_sha, group_table):
    """closed_sha: the stdout digest of the ssh_log collection receive5 verified (the end record's identity)."""
    token(closed_sha)
    need(sha(group_table) == PLAN)
    ended(end, blob)
    context, attempt = GRANT, ATTEMPT
    q = parse(blob)
    need(pack(q) + b'\n' == blob)
    head = dict(schema='S5-restricted-1', context=context, attempt=attempt, package=PACKAGE,
                scope='E9', training='pending_control', T1=False, V=False)
    need(set(head) | {'rows', 'summary'} == set(q) and all(q[k] == v for k, v in head.items()))
    plan = []
    for row in group_table.decode().splitlines()[1:]:
        j, a, k, b = row.split('\t')[2:6]
        plan.append((int(j), a, int(k), int(b)))
    plan.sort(key=lambda g: (g[0] or 20, g[3], g[1], g[2]))
    s = q['summary']
    need(s['release'] is False and s['zero_proven'] is False and s['extremes'] == 'screen only')
    need(s['scope'] == 'E9' and s['training'] == 'pending_control')
    need(s['proof'] == dict(oracle_agrees=True, cv_both=True, faults_covered=True))
    rows, passing, tables = map(items, (q['rows'], s['eligibility'], s['table_checks']))
    need(len(rows) == len(passing) == len(tables) == len(plan) == len(set(plan)) == 107)
    records = []
    for g, (key, row), (pkey, p), (tkey, t) in zip(plan, rows, passing, tables):
        need(key == pkey == tkey and tup(key) == g and row['passing'] == p)
        y = tup(p)
        need(y == tuple(i for i in SEEDS if i in y) and row['views'] == 6)
        need(row['table_check'] == t and t['primary'] == dict(group=key, scope='E9', passing=p,
             primary_rows=8 * (len(y) + int(len(y) >= 2)), training='pending_control'))
        need(tuple(a for a, _ in items(row['retained'])) == SEEDS)
        for a, c in items(row['retained']):
            need(c['seed'] == a and c['n'] == 5858 and c['n_eligible'] == 3247)
            need(set(c['first']) == {'S0', 'R_swap', 'H_cv_zero', 'H_cv'} and {'K1', 'K2', 'K7'} <= set(c))
        # An incomplete supplemental projection remains separately visible.
        extra = t.get('supplement', {})
        state = extra.get('status') if type(extra) is dict else None
        if state not in ('complete', 'incomplete', 'error', 'no_passing'):
            state = 'unverified'
        elif state == 'complete' and (not y or extra.get('columns') != 33 or
                                      extra.get('supplement_rows') != len(y) + int(len(y) >= 2)):
            state = 'unverified'
        records.append((g, y, t['primary']['primary_rows'], state, sha(pack([context, key, row]))))
    cohorts = {rec[1] for rec in records}
    joint = len(cohorts) == 1 and len(records[0][1]) >= 2
    need(s['joint_support'] is joint)
    events = []
    for ev in tup(s['fault_events']):
        target, member, name, pos, neg, module, line = tup(ev)
        need(tup(target) == (0, 'P2', 4, 0) and pos == 'control_accepted' and neg == 'mutation_rejected')
        need(type(module) is str and module and type(line) is int and line > 0)
        events.append((member, name, line, sha(pack([context, ev]))))
    expected = {(i, k) for i in SEEDS for k in ('physical', 'fold', 'views', 'sign', 'arms', 'native', 'draw')}
    expected.update(('joint', k) for k in ('pool', 'failed', 'report'))
    need(len(events) == 24 and {(i, k) for i, k, *_ in events} == expected)
    cv = {}
    for key, members in (('joint', SEEDS[:2]), ('seed only', SEEDS[:1])):
        d = s['directed_endpoints'][key]
        need(tup(d['passing']) == members and d['rows'] == (24 if key == 'joint' else 8))
        need(d['W2_fault'] in ('not_separated', 'rejected'))
        cv[key] = d['W2_fault']
    allowed = {(m, v) for m in ([(i,) for i in SEEDS] + ([records[0][1]] if joint else [])) for v in VIEWS}
    result = []
    for k, value in items(s['diagnostics']):
        sub, view = tup(k)
        members = tup(sub)
        need((members, view) in allowed and value['release'] is False)
        allowed.remove((members, view))
        if value.get('unresolved') is True:
            result.append((members, view, 'unresolved', value['eligible'], value['positive_amplitude']))
            continue
        need(set(value['anchors']) == {'P1a', 'P1b', 'P2'})
        flags = []
        for name in ('P1a', 'P1b', 'P2'):
            a = value['anchors'][name]
            need(a['certified'] is False and len(a['detail']) == 19)
            flags.append((name, a['recovered'], a['independent']['recovery'],
                          tuple(x['matched']['decreased'] for x in a['detail'][:3]),
                          a['independent']['decreased'], a['screen']['any_recovery'],
                          tuple(value['issues']['by_anchor'][name])))
        result.append((members, view, 'review', flags))
    need(not allowed)
    return dict(attempt=attempt, context=context, package=PACKAGE, closed=closed_sha,
                restricted=end['e9_sha256'], rows=records, events=events, cv=cv, joint=joint,
                diagnostics=result, zero_proven=False, certified=False, release=False)


def accept(n, stdout_sha, blob, group_table, verify=None):
    """One call after S5 p01 ends: receive5 on ssh_log record n, then the content.  verify is for PC tests only."""
    if verify is None:
        need(hashlib.sha256((HOME / 'receive5.py').read_bytes()).hexdigest() == RECEIVE5)
        if str(HOME) not in sys.path:
            sys.path.insert(0, str(HOME))
        import receive5
        need(Path(receive5.__file__).resolve() == HOME / 'receive5.py')
        need((receive5.GRANT, receive5.ATTEMPT, receive5.GROUPS) == (GRANT, ATTEMPT, GROUPS))
        verify = receive5.verify
    end = verify(n, stdout_sha)
    return project(blob, end, closed_sha=stdout_sha, group_table=group_table)
