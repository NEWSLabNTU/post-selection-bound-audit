"""Coordinator 29I PC boundary only, in a clean interpreter from T5."""
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
import json
import sys

R = Path(__file__).resolve().parent
PINS = [
    ('cl_mainline_coord_resume_20261226/takeover/P09_READER_CLAIM_29I.md', '461dd178554daf17c6a963e63e06314056bc69783a8609ace6f3ce3ec08d1027'),
    ('cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_READER_CLAIM_29I.txt', '9ce89f0ba920e4d9a103311b675d057b81773fbd1a0b43d3c4f100c9a9cc2177'),
    ('cl_mainline_coord_resume_20261226/takeover/NEXT_PRIMARY_29I.md', 'e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31'),
    ('cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_PRIMARY_29I.txt', '80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3'),
    ('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/writer29i.py', 'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e'),
    ('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/DEPLOY29I.json', '34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7'),
    ('cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py', 'bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5'),
    ('cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py', 'ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f'),
    ('cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py', '332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a'),
    ('cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py', '6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722'),
    ('cl_mainline_coord_resume_20261226/takeover/pair_services_29h.py', '55f88327c7777a759120cf79f5dc9f1cd73ae869639faef64feca5b2bef3715a'),
    ('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md', '32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
    ('C:/Users/12254/.codex/skills/research-core/SKILL.md', '2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),
    ('C:/Users/12254/.codex/skills/research-analysis/SKILL.md', 'c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f'),
    ('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/HANDOFF_P09_NEXT_29I_r2.md', '48d4bda2ec370cd14d9c6c8a0e8ca37af84760a70c9251db8ae49989dc565181'),
    ('cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/HANDOFF_P09_SUPPLY_29I_r2.md', '73676a49a5f303d05ffad0be81d9751c09f306a946a5d3b27af4683f03f3b37f'),
    ('cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/HANDOFF_P09_READER_CLAIM_29I.md', 'ddb7ba61481dd1bf1079f554e0813deba18de2446f68cf877b8844cae2c4d064'),
    (R / 'pair.py', sys.argv[1]),
    (R.parent / 'PLAN.md', sys.argv[2]),
]


def check(label, observed, expected):
    print(label, 'observed=', repr(observed), 'expected=', repr(expected), flush=True)
    if observed != expected:
        raise AssertionError(label)


def sha(raw):
    return sha256(raw).hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode('ascii')


def get(name, pin, when):
    data = Path(name).read_bytes()
    check(when + ' ' + str(name), sha(data), pin)
    return data


data = [get(path, pin, 'before') for path, pin in PINS]
for i in [0, 2]:
    rows = data[i+1].decode('utf-8-sig').splitlines()
    check('step 0', (rows[1], rows[-1]), ('draft sha256 after fill: ' + sha(data[i]), 'RESULT: PASS'))
manifest = json.loads(data[5])
items = [manifest['versions']] + manifest['modules']
check('required files', (len(items), items[0]['source']),
      (49, 'cl1331_wf_nuplan_142/evidence_link_pc_1228/VERSIONS.json'))
check('sources only', all(row['source'].endswith('.py') for row in items[1:]), True)
members = {}
for item in items:
    src = Path(item['source'])
    check('local ' + item['member'], src.is_absolute() or '..' in src.parts, False)
    members[item['member']] = get(src, item['sha256'], 'member')


def install(i):
    src = Path(PINS[i][0])
    name = src.stem
    check('free ' + name, name in sys.modules, False)
    m = sys.modules[name] = ModuleType(name)
    m.__file__ = str(src)
    exec(compile(data[i], str(src), 'exec', dont_inherit=True), vars(m))
    return m


entry = install(4)
cold = entry.load(data[5], members)
p, files, service = (sys.modules[n] for n in ('wf.lib.parent','file29','service_link'))
edge, registry, supply, claim = map(install, (6, 9, 7, 8))
check('same types', (cold.Scope is p.Scope, cold.Binding is service.Binding,
      edge.observe is files.observe, registry.Permit is edge.Permit,
      supply.service_link is service, claim.supply29i is supply,
      claim.Registry is registry.Registry, supply.Reader is edge.Reader), (True,)*8)
check('loaded-only state', cold.status()['state'], 'NEW')

K = ('primary','prior','forced','bilateral')
B = dict(primary=b'PC29H-A',prior=b'pc-prior',forced=b'pc-forced',bilateral=b'pc-bilateral')
SEEDS = (20261006,20261007,20261008)
day = b'pc-day'


def hand_binding(case):
    return service.Binding('Wayformer/nuPlan/7b', 'pc-pair-' + case, 29, sha(b'pkg'),
        sha(canon([['w','x']])), sha(day), tuple((s,sha(str(s).encode())) for s in SEEDS),
        service.version_pairs(members['VERSIONS.json']),
        tuple((k,'toy-'+k) for k in service.EXTERNAL), 'pc-writer', 'pc-reader')


def dummy_batch():
    # Only the original receipt checks run. No framing of actual workload inputs.
    class FakeBatch:
        fatal = None
        def __init__(self, *args):
            pass
        def run(self, proxy, host, **kw):
            ref = kw['commit']('artificial')
            proxy.complete(host, operations=())
            return (((ref,'ok'),'ok'),'ok'), dict(label='pc',forced=None,bilateral=None)
    wire = NS(SEEDS=SEEDS, header=lambda row, win: (row,win),
              check_order=lambda order, actual: check('toy keys', actual, order), Batch=FakeBatch)
    d = dict.fromkeys(('joint','post','daily3','link','sections','six','core','join','choice'))
    lib = NS(wire=wire, flow=NS(keys=lambda _: sha(canon([['w','x']]))), bands=NS(v2=None), **d)
    dummy = NS(flags=NS(writeable=False))
    capture = NS(rows=[dict(key='w',target_xy=dummy,mask30=dummy,
                            predictions_by_seed={s:(dummy,) for s in SEEDS})],
                 metrics=[(s,0,'w',dummy) for s in SEEDS], spent=False, errors=[])
    def close(host, *, operations):
        tuple(operations)
        capture.spent = True
        capture.rows = []
        capture.metrics = []
    capture.complete = close
    host = NS(main=NS(keys=('w',),packages={s:dict(metadata={'rows':['w']},
               windows=['x']) for s in SEEDS}))
    return lib, host, capture


def one(case, withdraw):
    print('CASE', case)
    obj = R / ('objects_' + case)
    adm = R / ('admin_' + case)
    obj.mkdir()
    adm.mkdir()
    check('blank', (list(obj.iterdir()), list(adm.iterdir())), ([],[]))
    j, m = obj.stat(), adm.stat()
    a = registry.Activation('fixture-' + case, hand_binding(case), obj, j.st_dev, j.st_ino, 10, 20)
    store = claim.Store(adm, m.st_dev, m.st_ino)
    auth = hand_binding(case)
    check('independent', a.binding is auth, False)
    kw = dict(store=store, principal='pc-reader', activation=a)
    check('initial', claim.status(**kw), 'UNCLAIMED')
    order, revoked, polls, parent_result, witness, released = [], False, [], [], [], []
    def source():
        k = K[min(len(order), 3)]
        polls.append((k, revoked))
        return registry.Snapshot(a, k, True, revoked)
    def confirmation():
        witness.append(True)
        return a.reference, parent_result[0]
    port, finish = claim.load(**kw, source=source, confirmed=confirmation, receipt_type=p.Receipt,
                              clock=lambda: 15)
    check('claimed', claim.status(**kw), 'UNCONFIRMED')
    writer = files.Writer(obj, 'pc-writer')
    writer.begin(auth)
    scope = p.Scope(auth.batch, auth.generation, auth.package, auth.keys, auth.day, (('w','x'),))
    outputs = service.Outputs(p, scope, auth, writer, port, lambda step: None)
    def transition(sc, host, capture, stage):
        nonlocal revoked
        if stage == 'read.primary':
            check('primary written', (writer.pending, (obj/'primary.commit').is_file()),
                  ('primary', True))
            revoked = withdraw
        if stage.startswith('confirmed.'):
            k = stage.split('.')[1]
            check('parent sequence', k, K[len(order)])
            writer.confirmed(k)
            order.append(k)
        return True
    lease = NS(live=transition, release=lambda: released.append(True))
    services = NS(acquire=lambda *args: lease, encode=lambda k, _: B[k], reader=outputs,
                  writer=outputs, means=NS(MENUS=()), open_means=None, scale=None, open_new=None,
                  ret=NS(), predictions=NS(check=None))
    lib, host, cap = dummy_batch()
    refusal = None
    try:
        _, _, receipts = p.run(lib, host, cap, scope, day, services)
        parent_result.append(receipts)
    except files.Stop as error:
        refusal = str(error)
    check('parent outcome', refusal, 'no live permission' if withdraw else None)
    check('release', released, [True])
    check('stages', order, [] if withdraw else list(K))
    check('pending', writer.pending, 'primary' if withdraw else None)
    check('prior to finish', claim.status(**kw), 'UNCONFIRMED')
    if withdraw:
        check('withheld', (parent_result, witness, polls), ([], [], [('primary',False)]*2 + [('primary',True)]))
    else:
        check('parent types', tuple(k for k, v in receipts.items() if type(v) is p.Receipt), K)
        token = sha(canon(asdict(a.binding)))
        for k in K:
            marker = canon([token,k,sha(B[k]),len(B[k])])
            check('parent receipt '+k, receipts[k], p.Receipt(a.binding.batch,29,
                 sha(b'pkg'), sha(canon([['w','x']])),k,sha(marker),sha(B[k])))
        check('private reconciliation', finish(), True)
        check('one witness', witness, [True])
        check('live stages', polls, [('primary',False)]*2 +
              [(k,False) for k in K for _ in range(4)] + [('bilateral',False)]*2)
    check('claim end', claim.status(**kw), 'UNCONFIRMED' if withdraw else 'CONFIRMED')
    check('admin files', sorted(x.suffix for x in adm.iterdir()),
          ['.taken'] if withdraw else ['.ok','.taken'])
    check('objects', sorted(x.name for x in obj.iterdir()), sorted(['attempt']+
          [k+e for k in (K[:1] if withdraw else K) for e in ('.body','.commit')]))


one('live', False)
one('revoked', True)
check('no production entry', cold.status()['state'], 'NEW')
for name, pin in PINS:
    get(name, pin, 'after')
print('PASS one cold load, four receipts confirmed, second issue revoked after primary commit')
