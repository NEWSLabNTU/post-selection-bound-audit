"""Original PC fixture for P09. Invoke once from T5, with check and plan pins."""
from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
PINS = [
    ('cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md', '11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35'),
    ('cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt', '73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57'),
    ('cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py', 'bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5'),
    ('cl1331_wf_nuplan_142/primary_29a/file29.py', 'a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205'),
    ('cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py', '054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b'),
    ('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/host29h.py', '6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65'),
    ('cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/HANDOFF_P09_EDGE_29H_r2.md', '5d89f680ec7027e23ded90a81ec77673790d390cbc94a853a4d313bec75876f5'),
    ('cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md', '32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
    ('C:/Users/12254/.codex/skills/research-core/SKILL.md', '2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),
    ('C:/Users/12254/.codex/skills/research-analysis/SKILL.md', 'c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f'),
    ('cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py', '6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722'),
    (HERE / 'check.py', sys.argv[1]),
    (HERE.parent / 'PLAN.md', sys.argv[2]),
]


def eq(label, actual, expected):
    print(label, 'observed=', repr(actual), 'expected=', repr(expected), flush=True)
    if actual != expected:
        raise AssertionError(label)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def pins(stage):
    result = []
    for name, expected in PINS:
        data = Path(name).read_bytes()
        eq(stage + ' ' + str(name), digest(data), expected)
        result.append(data)
    return result


def create(path, data):
    with path.open('xb') as handle:
        eq('created ' + str(path), handle.write(data), len(data))


raw = pins('before')
receipt = raw[1].decode('utf-8-sig').splitlines()
eq('receipt', receipt[-1], 'RESULT: PASS')
eq('receipt binding', receipt[1], 'draft sha256 after fill: ' + digest(raw[0]))
for i in (2, 3, 4, 5, 10):
    create(HERE / (Path(PINS[i][0]).name + '.input'), raw[i])


def load(i):
    path = Path(PINS[i][0])
    mod = ModuleType(path.stem)
    sys.modules[path.stem] = mod
    mod.__file__ = str(path.resolve())
    exec(compile(raw[i], mod.__file__, 'exec'), vars(mod))
    return mod


file, service, edge, reg = map(load, (3, 4, 2, 10))
kinds = ('primary', 'prior', 'forced', 'bilateral')
principal = 'fixture-reader'
b = service.Binding('Wayformer/nuPlan/7b', 'mock', 1, 'mock-package', 'mock-keys', 'mock-day',
    ((20261006, 'm6'), (20261007, 'm7'), (20261008, 'm8')), (('mock', 'test'),),
    tuple((k, 'fake') for k in ('host', 'p7', 'codec', 'predictions', 'retention',
                                'means', 'writer', 'reader', 'lease', 'prior_receipts')),
    'fixture-writer', principal)


def encode(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':')).encode('ascii')


def fixture(name):
    d = HERE / name
    d.mkdir()
    st = d.stat()
    token = digest(encode(asdict(b)))
    create(d / 'attempt', token.encode('ascii'))
    out = {}
    for k in kinds:
        body = ('hand-case/' + k).encode('ascii')
        marker = encode([token, k, digest(body), len(body)])
        create(d / (k + '.body'), body)
        create(d / (k + '.commit'), marker)
        out[k] = (b, k, digest(marker), digest(body), body)
    return reg.Activation('example-only', b, d, st.st_dev, st.st_ino, 10, 20), out


a, expected = fixture('example')
other, _ = fixture('coherent-copy')
s = reg.Snapshot(a, 'primary', True, False)
live = [s]
calls = []


def refresh():
    calls.append(live[0].purpose)
    return live[0]


registry = reg.Registry(principal, a, refresh, clock=lambda: 10)
reader = edge.Reader(service, registry, principal)
for k in kinds:
    live[0] = replace(s, purpose=k)
    eq('real lookup ' + k, reader.lookup(replace(b), k), expected[k])
eq('fresh polls', calls, [k for k in kinds for _ in range(4)])
eq('last live ns', edge.Reader(service, reg.Registry(principal, a, lambda: s,
   clock=lambda: 19), principal).lookup(replace(b), 'primary'), expected['primary'])


def probe(snap=s, poll=1, tic=10, held=a, who=principal, auth=b,
          targeted='primary', source=True):
    count = [0]
    def get():
        count[0] += 1
        return snap if count[0] == poll else s
    r = reg.Registry(who, held, get if source else None, clock=lambda: tic)
    return edge.Reader(service, r, who).lookup(auth, targeted)


cases = [
    ('missing source', 'independent source', dict(source=False)),
    ('missing anchor', 'activation', dict(held=None)),
    ('no projection', 'no live permission', dict(snap=None)),
    ('denied', 'no live permission', dict(snap=replace(s, authorized=False))),
    ('numeric allow', 'no live permission', dict(snap=replace(s, authorized=1))),
    ('numeric revoke', 'no live permission', dict(snap=replace(s, revoked=0))),
    ('revoked after read', 'no live permission', dict(poll=3, snap=replace(s, revoked=True))),
    ('late revoke', 'no live permission', dict(poll=4, snap=replace(s, revoked=True))),
    ('unknown purpose', 'purpose', dict(snap=replace(s, purpose='fifth'))),
    ('wrong request', 'purpose', dict(targeted='prior')),
    ('stage drift at address', 'unbound location', dict(poll=2, snap=replace(s, purpose='prior'))),
    ('early', 'inactive', dict(tic=9)),
    ('expired', 'inactive', dict(tic=20)),
    ('float time', 'inactive', dict(tic=10.0)),
    ('alias reader', 'identity', dict(who=b.writer_id)),
    ('writer requested new generation', 'request binding', dict(auth=replace(b, generation=2))),
    ('copy with coherent files', 'activation changed', dict(poll=2, snap=replace(s, activation=other))),
]
for key, value, reason in (
    ('reference', 'next', 'activation changed'),
    ('start_ns', 9, 'activation changed'),
    ('end_ns', 21, 'activation changed'),
    ('end_ns', 20.0, 'interval'),
    ('inode', a.inode+1, 'activation changed'),
    ('device', True, 'registered directory'),
    ('directory', other.directory, 'activation changed'),
):
    cases.append(('live ' + key + ' ' + reason, reason,
                  dict(poll=4, snap=replace(s, activation=replace(a, **{key: value})))))
for key, value, reason in (
    ('generation', True, 'generation'),
    ('generation', 2, 'activation changed'),
    ('reader_id', 'wrong', 'identity'),
    ('writer_id', principal, 'identity'),
    ('domain', 'other', 'identity'),
    ('keys', 'other', 'activation changed'),
    ('software', (('mock', ' '),), 'versions'),
    ('systems', ((20261006.0, 'm6'),) + b.systems[1:], 'systems'),
    ('external', b.external[::-1], 'components'),
):
    wrong = replace(b, **{key: value})
    cases.append(('live binding ' + key + ' ' + reason, reason,
                  dict(poll=3, snap=replace(s, activation=replace(a, binding=wrong)))))
for label, reason, args in cases:
    try:
        probe(**args)
    except file.Stop as failure:
        eq(label, str(failure), reason)
    else:
        raise AssertionError('unexpected acceptance ' + label)
eq('negative cases', len(cases), 33)
pins('after')
print('PASS positives=5 negatives=33 PC only')
