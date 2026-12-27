"""PC only. Research 11 acting as the HP07 origin side for a05 (owner ruling 2026-12-19, question 3).
Method = research 10's a04/authority04.py, applied a04 -> a05. No order, no access.

usage: python -I -B authority05.py <T5> <synthetic pass record> <synthetic hold record>
"""
from pathlib import Path
import json, hashlib, zipfile, ast, sys

D = Path(__file__).resolve().parent
T = Path(sys.argv[1])
SYN, HOLD = sys.argv[2:]
A = T / 'cl1329_hp_origin/a04'
J = D.parent / 'accept'
H = lambda b: hashlib.sha256(b).hexdigest()


def put(name, v):
    if not isinstance(v, bytes):
        v = json.dumps(v, sort_keys=True, separators=(',', ':')).encode()
    with (D / name).open('xb') as f:
        f.write(v)
    print(name, H(v))
    return H(v)


def check(p, h):
    assert H(p.read_bytes()) == h, p
    return h


def record(n):
    p = T / 'cl131_post_seed2_tools/phase_b/ssh_log' / (str(n) + '_10.4.42.241')
    b = (p / 'stdout.txt').read_bytes()
    m = json.loads((p / 'meta.json').read_bytes())
    assert m['host'] == '10.4.42.241' and m['rc'] == 0 and m['stdout_sha256'] == H(b), n
    return b


owner = check(J / 'OWNER.txt', '0b4e0e47b8ce3954847cb97e57fbfb92e7c5b9c9f8ff861f400090dc8c91f27c')
priority = H((J / 'PRIORITY.txt').read_bytes())
ruling = H((J / 'TERMS_A05.txt').read_bytes())
count = record(9877)
failure = check(T / 'cl131_post_seed2_tools/phase_b/ssh_log/9877_10.4.42.241/stdout.txt', '48e9c9dd5a3e1262e946032c7b5283ad29d4c4cf2d728f5bfe7a34dd987769e6')
x = json.loads(count)
assert x['complete_pairs'] and x['invalid'] == 0 and x['counts'] == dict(START=1, CONSUME=24104, OK=24104, STOP=0, CLOSED=1)
assert x['H_closed'] and x['cpu_bound'] and x['lease'] == [True, False, False] and x['claim06'] is False and x['gpu06'] == [False, False]
assert x['weight06_order'] == ['START'] and x['child1.fault'][1:] == ['model', 'cl1307_hp_heldout/weights.py', 31, 'KeyError']
back = record(9878).decode()
hb = check(T / 'cl131_post_seed2_tools/phase_b/ssh_log/9878_10.4.42.241/stdout.txt', 'bca429b1c9cc11dc4ac8ba719ef563332f4605de6e82488025dc11a4f084d78a')
_, order, slot, p, a = back.splitlines()[1].split()
assert order == slot and 'home_lock_count 0' in back and 'retained_stop True settled False registry_close False cpu True admin False' in back
outer = H(record(9876))
previous = check(A / 'lock_chain04.json', 'c8e937ce44d74333f6734ed04437745cf34d670dde4b71f7d069413190b53e30')
locks = json.loads((A / 'lock_chain04.json').read_bytes())
assert locks['prior']['HP07-a03']['counts'] == dict(START=1, CONSUME=24104, OK=24104, STOP=0, CLOSED=0)
locks['prior']['HP07-a04'] = dict(P=p, PA=a, slot=slot, receipt=hb, failure=failure, approval=locks['approval'], terms=locks['terms'],
                                  cpu_closed=True, lease=['20261006'], weights_read=0, weight06_order=x['weight06_order'],
                                  **{k: x[k] for k in ('journal_sha', 'head_sha', 'tail_sha', 'counts', 'plan')})
locks['prior_receipts'].update({'9876': outer, '9877': failure, '9878': hb})
locks.update(run='HP07-a05', order=None, previous=previous, approval=owner, terms=ruling, priority=priority, status='CONDITIONAL_APPROVAL_NO_ORDER',
             limits=dict(H_already_each=3, H_this_run_each=1, H_total_each=4, weights_already_each=0, weights_total_each=1))
check(D / 'bindings.json', '85a204d54ef20a68e46c5cd01bffd31cbaf18f65a3d0683fe1675dc5c556ff9e')
pins = json.loads((D / 'bindings.json').read_bytes())
check(D / 'bound24_r2.zip', pins['BUNDLE24'])
with zipfile.ZipFile(D / 'bound24_r2.zip') as z:
    files = json.loads(z.read('cl1312_hp_origin/files.json'))
synthetic = {SYN: H(record(SYN)), HOLD: H(record(HOLD))}
assert b'transport, reducer, terminal, aggregate PASS' in record(SYN) and b'PROJECTION committed and bound by the host routine' in record(SYN)
assert b'transport, reducer, terminal, aggregate PASS' in record(HOLD) and b'PROJECTION held with marker, run unaffected' in record(HOLD)
note = ('Same boot required. Original a01, a02, a03 and a04 locks remain. New independent order only. Maximum four H reads and one weight read '
        'per member across all five runs. Refresh live observations before commitment.')
scope = dict(run='HP07-a05', successor_approval=owner, predecessor_failure=failure, successor_terms=ruling,
             prior_lock_chain=put('lock_chain05.json', locks), historical_observations=note)


def read(n):
    x = json.loads((A / n).read_bytes())
    x.update(scope)
    return x


common = {}
for k, n in [('device', 'device29_r2.json'), ('environment', 'environment29_r2.json'), ('inputs', 'inputs_evidence29_r2.json')]:
    x = read(n)
    if k == 'environment':
        x.update(program={path: files[path] for path in x['program']}, synthetic_a05=synthetic,
                 finding='Same pinned runtime and private propagation. a04 passed all three historical checks together and wrote cpu.closed; '
                         'child1 then stopped at weights.py line 31, KeyError, before any weight read. Cause reproduced on synthetic data: '
                         'torch 2.11 user name lookup for its default cache folder inside the sandbox. a05 names that folder in the sandbox '
                         'environment, nothing else of the runtime changes. No new live clearance inferred.')
    if k == 'inputs':
        x.update(bound=pins['BUNDLE24'], plan=pins['PLAN'], objects=pins['OBJECTS'],
                 scope='a01 no business read. a02, a03 and a04 each all 24104 H members CONSUME and OK. a04 CLOSED 1, cpu.closed, one lease, '
                       'no weight read. a05 one further H pass only. All three CPU checks required before weights.')
    common[k] = put(n, x)
offer = read('offer29.json')
offer.update(common_sha256=common)
offer['site_identity'].update(run=scope['run'], manifest=pins['MANIFEST'])
offer['holder_commitment'] = ('Retain a01, a02, a03 and a04 locks. No preemption. On accepted allocation maintain exclusion through HP07-a05 '
                              'Registry.close or authorized failure handback. No other incremental work, no replacement or automatic retry.')
holder = read('holder29.json')
holder.update(offer=put('offer29.json', offer), common=common, commitment=offer['holder_commitment'],
              scope='HP07 original holder role, carried for a05 by research 11 under the owner ruling in successor_approval. No inherited '
                    'order, no self-assigned lease. Acceptance, origin and reconciliation are one session for a05, not independent ones.',
              limits=holder['limits'] + ' a05 adds a projection save of at most 96 GiB in the run domain, counted in the project disk cap.')
hp = put('holder29.json', holder)
for n in ('origin29.py', 'inputs29.py'):
    raw = (A / n).read_bytes().replace(b'HP07-a04', b'HP07-a05').replace(H((A / 'holder29.json').read_bytes()).encode(), hp.encode())
    ast.parse(raw, feature_version=(3, 10))
    put(n, raw)
