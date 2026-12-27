"""PC test of l241/receipt_p01.py (research 11, 2026-12-22).  Invented data only; no server, no label.

Good cases (must be accepted):
  G1/G2  the old receipt test's metadata fixture (cl1330_keyan10/ndp/s5_final/check_receipt.py), written through the
         p01 package's own Sink with the p01 identity, stable and unstable cohorts;
  G3     the real S5 code's output from the PC three-lane run (runs/f4/L3/restricted/E9.json, invented data),
         re-headed with the p01 identity.
Each with a three-lane end result shaped as receive5.verify returns it.
Refusals (each must raise ValueError): the old package's identity (owner's required negative), the old end form with
20 exit codes, single-field end violations, and the old test's content mutations.
"""
import hashlib, json, sys, tempfile
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
PORT = HERE.parent
sys.path[:0] = [str(PORT / 'l241'), str(PORT / 'nl04/code')]
import receipt_p01 as R
from site_custody import SEEDS, Sink, sha, parse, pack

OLD = dict(package='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604',
           attempt='E9-S5-125705-a01-r3',
           context='090e56670d486a7bf8d98038b8dd1d7edae2d1006c3bb623c5b55dd113d186a0')
plan = (PORT / 'nl04/code/retained107/GROUPS_CL1318.tsv').read_bytes()
assert sha(plan) == R.PLAN
CLOSED = sha(b'PC fixture collection stdout')
g = []
for l in plan.decode().splitlines()[1:]:
    j, a, k, b = l.split('\t')[2:6]
    g.append((int(j), a, int(k), int(b)))
g.sort(key=lambda k: (k[0] or 20, k[3], k[1], k[2]))


def fixture(stable):
    """The old receipt test's fixture, unchanged except identity and Sink source (p01 package)."""
    by = {s: set(('physical', 'fold', 'views', 'sign', 'arms', 'native', 'draw')) for s in SEEDS}
    joint = {'pool', 'failed', 'report'}
    events = [((0, 'P2', 4, 0), s, k, 'control_accepted', 'mutation_rejected', 'synthetic', 1)
              for s, ks in [*by.items(), ('joint', joint)] for k in sorted(ks)]
    cv = {'joint': dict(passing=SEEDS[:2], rows=24, W2_fault='rejected'),
          'seed only': dict(passing=SEEDS[:1], rows=8, W2_fault='not_separated')}
    proof = NS(events=events, by_seed=by, detected=joint, endpoints=cv,
               cv_both=lambda: True, faults=lambda: True, finished=True)
    rows = {}
    for i, key in enumerate(g):
        u = SEEDS[:2 if stable else i % 4]
        count = len(u) + int(len(u) >= 2)
        state = ('no_passing', 'incomplete', 'complete', 'error')[i % 4] if not stable else 'complete'
        c = dict(primary=dict(group=key, scope='E9', passing=u, training='pending_control', primary_rows=count * 8),
                 supplement=dict(status=state, columns=33, supplement_rows=count))
        a = {s: dict(seed=s, n=5858, n_eligible=3247, first=dict.fromkeys(('S0', 'R_swap', 'H_cv', 'H_cv_zero')),
                     K1={}, K2={}, K7={}) for s in SEEDS}
        rows[key] = dict(table_check=c, passing=u, views=6, choices={}, moves={}, retained=a,
                         eligible={}, matched_joint=stable, cells={})
    diagnostics = {}
    for sub in [(s,) for s in SEEDS] + ([SEEDS[:2]] if stable else []):
        for view in R.VIEWS:
            if stable and sub != SEEDS[2:]:
                anchors = {name: dict(certified=False, recovered=False, independent=dict(recovery=False, decreased=False),
                                      detail=[dict(matched=dict(decreased=False))] * 19, screen=dict(any_recovery=False))
                           for name in ('P1a', 'P1b', 'P2')}
                val = dict(anchors=anchors, issues=dict(by_anchor={k: ['review'] for k in anchors}), release=False)
            else:
                val = dict(unresolved=True, eligible=False, positive_amplitude=True, release=False)
            diagnostics[sub, view] = val
    summary = dict(table_checks={k: r['table_check'] for k, r in rows.items()}, training='pending_control',
                   scope='E9', eligibility={k: r['passing'] for k, r in rows.items()}, faults_by_seed=by,
                   joint_faults=joint, directed_endpoints=cv, fault_events=tuple(events), release=False,
                   zero_proven=False, extremes='screen only', diagnostics=diagnostics,
                   proof=dict(oracle_agrees=True, cv_both=True, faults_covered=True),
                   moves={}, amplitudes={}, joint_support=stable)
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'fixture'
        pin = Sink(f, R.GRANT, R.ATTEMPT, R.PACKAGE).receive(rows, summary, proof, g)
        data = f.read_bytes()
    assert sha(data) == pin
    return data


def real_L3(registered_counts=True):
    """The invented data hold 25 windows per seed (run01 of this test stopped there: the receipt's registered
    5858/3247 check refused it).  The good case sets only those two counts to the registered values; the raw
    counts are kept as a refusal case below."""
    q = parse((PORT / 'runs/f4/L3/restricted/E9.json').read_bytes())
    q.update(context=R.GRANT, attempt=R.ATTEMPT, package=R.PACKAGE)
    if registered_counts:
        for key, row in q['rows']['@pairs']:
            for a, c in row['retained']['@pairs']:
                assert (c['n'], c['n_eligible']) == (25, 25)
                c.update(n=5858, n_eligible=3247)
    return pack(q) + b'\n'


def end_for(blob):
    lane = lambda n: dict(rc=0, groups=n, first_group_s=1, estimate_s=2, elapsed_s=3, cpu_s=4, peak_bytes=5,
                          maxrss_kib=6)
    return dict(attempt=R.ATTEMPT, lanes=dict(A=lane(36), B=lane(36), C=lane(35)), buckets=20, groups=107,
                e9_bytes=len(blob), e9_sha256=sha(blob))


def call(blob, end=None, closed=CLOSED, table=plan):
    return R.project(blob, end_for(blob) if end is None else end, closed_sha=closed, group_table=table)


refused = []


def reject(label, blob, end=None, **kw):
    try:
        call(blob, end, **kw)
    except ValueError:
        refused.append(label)
        return
    raise AssertionError('missing rejection: ' + label)


def reheaded(blob, **head):
    q = parse(blob)
    q.update(head)
    return pack(q) + b'\n'


def mutate(label, blob, fn):
    z = parse(blob)
    fn(z)
    reject(label, pack(z) + b'\n')


def end_mut(label, blob, fn):
    e = deepcopy(end_for(blob))
    fn(e)
    reject(label, blob, e)


good = {}
reject('G3 raw: invented data with 25 windows per seed', real_L3(False))
for name, blob in (('G1 fixture stable', fixture(True)), ('G2 fixture unstable', fixture(False)),
                   ('G3 real S5 code output (PC L3, invented data)', real_L3())):
    out = call(blob)
    assert out['attempt'] == R.ATTEMPT and out['context'] == R.GRANT and out['package'] == R.PACKAGE
    assert out['restricted'] == sha(blob) and out['closed'] == CLOSED
    assert not out['certified'] and not out['release'] and not out['zero_proven']
    assert len(out['rows']) == 107 and len(out['events']) == 24
    assert len(set(x[-1] for x in out['rows'])) == 107 and len(set(x[-1] for x in out['events'])) == 24
    good[name] = blob
    print('ACCEPTED', name, '| rows', len(out['rows']), 'events', len(out['events']), 'joint', out['joint'],
          'diagnostics', len(out['diagnostics']))

for base_name, blob in good.items():
    tag = base_name.split()[0]
    # Owner's required negative: the old package's identity must be refused.
    reject(tag + ' old package in head', reheaded(blob, package=OLD['package']))
    reject(tag + ' old attempt in head', reheaded(blob, attempt=OLD['attempt']))
    reject(tag + ' old context in head', reheaded(blob, context=OLD['context']))
    old_head = reheaded(blob, **OLD)
    reject(tag + ' old identity complete (head + matching end)', old_head,
           dict(end_for(old_head), attempt=OLD['attempt']))
    reject(tag + ' old end form (20 exit codes)', blob,
           dict(context=OLD['context'], attempt=OLD['attempt'], groups=107, buckets=20,
                exits={str(i): 0 for i in range(20)}, private_sha=sha(blob), cpu_ns=100))
    end_mut(tag + ' end attempt old', blob, lambda e: e.update(attempt=OLD['attempt']))
    end_mut(tag + ' lane C rc 1', blob, lambda e: e['lanes']['C'].update(rc=1))
    end_mut(tag + ' lane B 35 groups', blob, lambda e: e['lanes']['B'].update(groups=35))
    end_mut(tag + ' lane C missing', blob, lambda e: e['lanes'].pop('C'))
    end_mut(tag + ' 19 buckets', blob, lambda e: e.update(buckets=19))
    end_mut(tag + ' E9 digest other', blob, lambda e: e.update(e9_sha256='e' * 64))
    end_mut(tag + ' E9 size other', blob, lambda e: e.update(e9_bytes=e['e9_bytes'] + 1))
    end_mut(tag + ' cpu 0', blob, lambda e: e['lanes']['A'].update(cpu_s=0))
    reject(tag + ' closed digest not hex', blob, closed='x' * 64)
    reject(tag + ' group table other', blob, table=plan + b'\n')
    mutate(tag + ' rows reversed', blob, lambda z: z['rows']['@pairs'].reverse())
    mutate(tag + ' one fault event dropped', blob, lambda z: z['summary']['fault_events']['@tuple'].pop())
    mutate(tag + ' joint support flipped', blob,
           lambda z: z['summary'].update(joint_support=not z['summary']['joint_support']))
    mutate(tag + ' T1 true', blob, lambda z: z.update(T1=True))
    mutate(tag + ' release true', blob, lambda z: z['summary'].update(release=True))

# accept(): the pinned receive5.py is the accepted one and shares the identity; the result passes through.
raw5 = (PORT / 'l241/receive5.py').read_bytes()
assert hashlib.sha256(raw5).hexdigest() == R.RECEIVE5
import receive5
assert (receive5.GRANT, receive5.ATTEMPT, receive5.GROUPS) == (R.GRANT, R.ATTEMPT, R.GROUPS)
blob = good['G3 real S5 code output (PC L3, invented data)']
out = R.accept(1, CLOSED, blob, plan, verify=lambda n, s: end_for(blob))
assert out['restricted'] == sha(blob)
try:
    R.accept(1, CLOSED, blob, plan, verify=lambda n, s: dict(end_for(blob), attempt=OLD['attempt']))
    raise AssertionError('accept passed an old end')
except ValueError:
    refused.append('accept with old end attempt')
print('accept(): receive5.py pin', R.RECEIVE5[:8], 'and identity match; pass-through accepted; old end refused')
print('REFUSED', len(refused), 'of', len(refused), 'violations:')
for r in refused:
    print('  -', r)
print('RESULT: PASS')
