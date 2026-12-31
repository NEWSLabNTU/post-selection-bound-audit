"""08 only. Import from the existing issuer with its authenticated modules and receipts.

g is the original B01 b01_defer_receipt module. i01 and b01 are the independent
COMPLETE and B10 administrative frames. No worker, truth access or signature here.
"""
import ast
from collections import Counter
from pathlib import Path


def issue_c3(g, i01, b01, out):
    """Resume at the original receipt boundary, leaving the B01 exit untouched."""
    from wfledger.history import load_cache_index
    from wfledger.ledger import Ledger
    from wfledger.storage import canonical, digest, json_new, json_verified

    need, match = g.need, g.match
    need(g.SEED == 20261008, '08 only')
    parent = json_verified(g.VIEW / 'complete.json', i01['sha'])
    g.check_parent(parent)
    match(parent, inputs_receipt=g.REUSE_SHA)
    match(i01, **parent)
    match(g.doc(g.VIEW / 'rank.exit.json'), name='rank', rc=0)
    rank = json_verified(g.VIEW / 'rank_s08.json', parent['rank_sha'])
    g.gate_rank(rank)
    formal = Ledger(g.idx('formal'), parent['indices']['formal'])
    match(formal.header, packing='formal', source_header_sha256=parent['headers']['formal'],
          ledger_jsonl_sha256=parent['ledgers']['formal'], cache_sha256=parent['cache'])
    match(formal.header['model'], **g.HDR, checkpoint_epoch=40)
    counts = dict(Counter(a['kind'] for w in formal.windows for a in w['actions']))
    match(rank, evidence=counts, actions=sum(counts.values()), windows=len(formal.windows))

    # The independent history cache and formal index use the same CL807 order.
    src = (g.G / 'bundle/cl807_forward.py').read_bytes()
    need(digest(src) == g.PINS['bundle/cl807_forward.py'], 'ordinal source')
    fn, = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef)
           and n.name == 'window_ordinals']
    ns = {}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), 'cl807_forward.py', 'exec'), ns)
    ordered = ns['window_ordinals']
    ids = list(ordered(formal.windows))
    cache = load_cache_index(g.G / 'cache', parent['cache'])
    need(ids == list(ordered(cache['windows'])), 'formal/cache ordinal mismatch')
    ws = digest(canonical(ids))

    folder = g.ROOT / 'B01' / 'b10_s08'
    b10 = json_verified(folder / 'SUMMARY.json', b01['sha'])
    g.b10(b10)  # original support, program, job and certificate checks
    match(b10, status='over_line', detail_sha256=b01['detail'])
    g.pin(folder / 'DETAIL.json', b01['detail'])
    facts = b10['facts']
    match(b01, status=b10['status'], **{k: facts[k] for k in
          ('informative', 'controls', 'controls_over_1mm', 'over_1mm', 'top1_changes')})
    need(0 < facts['informative'] <= facts['orders'] and
         0 < facts['controls_over_1mm'] <= facts['controls'] and
         0 < max(facts['over_1mm'], facts['top1_changes']) <= facts['informative'],
         'original B10 support and verdict')

    binding = dict(**g.HDR, formal_sha256=formal.sha256, cache_sha256=parent['cache'],
                   input_window_set_sha256=ws, code_sha256=g.GATE)
    common = dict(scope='production', binding=binding, window_set_sha256=ws)
    pair = dict(RANK=dict(**common, gate='RANK', status='pass', evidence=counts,
                          raw_sha256=parent['rank_sha']),
                B10=dict(**common, gate='B10', status=b10['status'],
                         evidence=dict(informative=facts['informative'],
                                       order_sha256=g.ORDERS, raw_sha256=b01['detail'])))
    out = Path(out)
    out.mkdir(mode=0o700)
    refs = {}
    for name, doc in pair.items():
        path = out / (name + '.json')
        json_new(path, doc)
        refs[name] = dict(path=str(path), sha256=digest(canonical(doc) + b'\n'))
    return refs


def investigation_c4(g, refs, j01_dir, proof, j01_request):
    """Use REVIEW.proof and the request bytes already bound by receive28.config."""
    from wfledger.storage import canonical, digest, json_new, json_verified

    tree = ast.parse('\n'.join(j01_request.decode().splitlines()[4:-1]))
    keys = {'SEED', 'CK', 'GATE', 'JOB_SHA', 'ORDERS', 'DETAIL', 'D_RULES', 'EXACT', 'F_BUNDLE'}
    pins = {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
            and n.targets[0].id in keys}
    b10 = json_verified(refs['B10']['path'], refs['B10']['sha256'])
    g.match(b10, gate='B10', status='over_line')
    g.match(b10['binding'], **g.HDR, code_sha256=g.GATE)
    g.match(b10['evidence'], raw_sha256=pins['DETAIL'], order_sha256=g.ORDERS)
    g.match(pins, SEED=g.SEED, CK=g.CK, GATE=g.GATE, JOB_SHA=g.JOB_SHA, ORDERS=g.ORDERS,
            D_RULES=dict(D1=True, D2=False, D3=False, D4=True))
    j = Path(j01_dir)
    review = json_verified(j / 'review.json', proof)
    rules = dict(N1=True, N2=True, N3=True, N4=True)
    g.match(review, stage='J01', state='checked', rc=0, rules=rules)
    near = json_verified(j / 'judgment.json', review['summary'])
    g.match(near, gate='B10_NEIGHBOURS', status='pass', rules=rules,
            labels_read=False, program_sha256=pins['F_BUNDLE']['neighbours28.py'])
    for tag, key in [('D01', 'cause'), ('G01', 'geometry'), ('F01', 'forward')]:
        parent = review['parents'][tag]
        g.match(parent, proof=pins['EXACT'][tag])
        g.match(near, **{key + '_sha256': parent['rows']})
    doc = dict(schema='cl1332-order-investigation-v1', b10_sha256=refs['B10']['sha256'],
               status='complete', cause_resolved=True, rules=rules, **g.HDR,
               judgement_sha256=review['summary'], geometry_sha256=near['geometry_sha256'],
               forward_sha256=near['forward_sha256'], cause_sha256=near['cause_sha256'],
               facts=near['facts'], labels_read=False)
    path = Path(refs['B10']['path']).with_name('ORDER_INVESTIGATION.json')
    json_new(path, doc)
    return dict(path=str(path), sha256=digest(canonical(doc) + b'\n'))


def bind_c4(pc, adapter, formal, refs, investigation, order_excerpt, owner_ref, ruling_ref):
    """Use the actual independent ruling and the original dev precondition, order only."""
    _, rationale, field, decision = adapter.excerpt(order_excerpt, 'ORDER')
    ruling = pc.pinned(ruling_ref)
    if (pc.SEED != 20261008 or ruling['owner_disposition'] != owner_ref or
            ruling[field] != decision or ruling['rationale'] != rationale or
            ruling['investigation'] != investigation):
        raise ValueError('08 order parents')
    request = dict(split='dev', receipts=refs, order_decision=ruling_ref)
    pc.check_preconditions(request, formal, None, False)
    return request
