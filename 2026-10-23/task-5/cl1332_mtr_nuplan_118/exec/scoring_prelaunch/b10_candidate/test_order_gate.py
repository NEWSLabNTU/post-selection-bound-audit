"""One case that must pass and one single-field violation per rule that must be refused; run through check_preconditions itself with a stand-in ledger.
usage: test_order_gate.py CANDIDATE_DIR WORK_DIR"""
import ast
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

B, W = Path(sys.argv[1]) / 'candidate_01', Path(sys.argv[2]).resolve()
sys.path.insert(0, str(B))
# access_io and f3_inputs import the label reader and server-only packages; the three plain functions preconditions.py takes from them are cut out of the bundle's own files
from wfledger.storage import json_verified  # noqa: E402
for name, want in (('f3_inputs', ('require',)), ('access_io', ('pinned', 'inside'))):
    m = type(sys)(name)
    m.__dict__.update(json_verified=json_verified, Path=Path)
    if name == 'access_io':
        m.require = sys.modules['f3_inputs'].require
    tree = ast.parse((B / (name + '.py')).read_text(encoding='utf-8'))
    body = [x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name in want]
    assert len(body) == len(want), name
    exec(compile(ast.Module(body=body, type_ignores=[]), name, 'exec'), m.__dict__)
    sys.modules[name] = m
import preconditions as P  # noqa: E402
W.mkdir()
sha = lambda b: hashlib.sha256(b).hexdigest()
count = [0]


def new(doc):
    count[0] += 1
    p, b = W / ('%03d.json' % count[0]), json.dumps(doc, sort_keys=True).encode()
    p.write_bytes(b)
    return dict(path=str(p), sha256=sha(b))


H = 'ab' * 32
formal = NS(header=dict(model=dict(checkpoint_sha256=H), cache_sha256='cd' * 32), sha256='ef' * 32,
            windows=[dict(window_id='w%d' % i, input_sha256=[H], actions=[dict(kind='S0'), dict(kind='D'), dict(kind='R')]) for i in range(3)])
P.window_set_sha256 = lambda led: '12' * 32                # stand-in: the real one is unchanged code
binding = dict(seed=P.SEED, checkpoint_sha256=H, formal_sha256=formal.sha256, cache_sha256='cd' * 32, input_window_set_sha256='12' * 32, code_sha256=H)
rank = new(dict(gate='RANK', status='pass', scope='production', window_set_sha256='12' * 32, binding=binding, evidence=dict(S0=3, D=3, R=3)))


def b10_doc(status):
    return dict(gate='B10', status=status, scope='production', window_set_sha256='12' * 32, binding=binding, evidence=dict(informative=12800, order_sha256=H, raw_sha256=H))


def chain(b10, ev=(), ow=(), ru=()):
    e = dict(schema='cl1332-order-investigation-v1', b10_sha256=b10['sha256'], status='complete', cause_resolved=True, rules=dict(N1=True, N2=True, N3=True, N4=True), seed=P.SEED, checkpoint_sha256=H,
             judgement_sha256=H, geometry_sha256=H, forward_sha256=H, cause_sha256=H)
    e.update(ev)
    er = new(e)
    o = dict(b10_sha256=b10['sha256'], decision='include', owner='owner', investigation_sha256=er['sha256'])
    o.update(ow)
    r = dict(schema='cl1332-order-disposition-v1', b10_sha256=b10['sha256'], decision='include', reviewer='reviewer', owner='owner', rationale='text', investigation=er, owner_disposition=new(o))
    r.update(ru)
    return new(r)


def run(b10, decision=None, rank_ref=rank):
    req = dict(split='dev', receipts=dict(RANK=rank_ref, B10=b10))
    if decision is not None:
        req['order_decision'] = decision
    try:
        P.check_preconditions(req, formal, W, False)
        return 'accepted'
    except (ValueError, KeyError) as e:
        return 'refused: ' + str(e)


over, good = new(b10_doc('over_line')), new(b10_doc('pass'))
other = new(dict(b10_doc('over_line'), note='another receipt'))
broken = dict(chain(over), sha256='00' * 32)
res = {
    'accept: a receipt that passed, no ruling': run(good) == 'accepted',
    'accept: over the line, cause resolved, owner signed': run(over, chain(over)) == 'accepted',
    'refuse: over the line without a ruling': run(over),
    'refuse: a ruling given for a receipt that passed': run(good, chain(good)),
    'refuse: status fail even with a ruling': run(*(lambda b: (b, chain(b)))(new(b10_doc('fail')))),
    'refuse: ruling for another receipt': run(over, chain(other)),
    'refuse: ruling digest wrong': run(over, broken),
    'refuse: investigation not complete': run(over, chain(over, ev=dict(status='open'))),
    'refuse: cause not resolved': run(over, chain(over, ev=dict(cause_resolved=False))),
    'refuse: one of the four rules failed': run(over, chain(over, ev=dict(rules=dict(N1=True, N2=True, N3=False, N4=True)))),
    'refuse: investigation of another seed': run(over, chain(over, ev=dict(seed=20261009))),
    'refuse: investigation of another checkpoint': run(over, chain(over, ev=dict(checkpoint_sha256='cd' * 32))),
    'refuse: investigation without a result digest': run(over, chain(over, ev=dict(forward_sha256=None))),
    'refuse: owner did not sign': run(over, chain(over, ow=dict(owner=''))),
    'refuse: owner said exclude': run(over, chain(over, ow=dict(decision='exclude'))),
    'refuse: owner signed another investigation': run(over, chain(over, ow=dict(investigation_sha256='00' * 32))),
    'refuse: ruling without a reviewer': run(over, chain(over, ru=dict(reviewer=' '))),
    'refuse: RANK over the line cannot be settled this way': run(over, chain(over), new(dict(json.loads(Path(rank['path']).read_text()), status='over_line'))),
}
bad = 0
for k, v in res.items():
    ok = v is True if k.startswith('accept') else isinstance(v, str) and v.startswith('refused')
    bad += not ok
    print('PASS' if ok else 'FAIL', k, '' if v is True else v)
print('ORDER_GATE', 'PASS' if not bad else 'FAIL', '%d/%d' % (len(res) - bad, len(res)))
sys.exit(1 if bad else 0)
