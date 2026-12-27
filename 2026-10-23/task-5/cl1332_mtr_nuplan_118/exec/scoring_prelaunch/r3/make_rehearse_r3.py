"""rehearse_mtr.py for the third bundle, by exact edits of the bound one"""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
s = (H.parent / 'bundle_s06_bound/candidate_01/rehearse_mtr.py').read_text(encoding='utf-8')


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100])
    s = s.replace(a, b)


rep("usage: python -B rehearse_mtr.py ROOTNAME FORMAL_INDEX FORMAL_SHA CERT_INDEX CERT_SHA FORMAL_RAW_SHA CERT_RAW_SHA",
    "The object-order receipt has the real form, over the line with a disposition.  small: a ledger of a few windows, all cases.  full: the whole ledger on the registered\n"
    "evaluation list, one complete scoring and every case that must be refused before the label file; the damage cases R13-R16 belong to small.\n"
    "usage: python -B rehearse_mtr.py ROOTNAME FORMAL_INDEX FORMAL_SHA CERT_INDEX CERT_SHA FORMAL_RAW_SHA CERT_RAW_SHA small|full")
rep("from collections import Counter\n", "from collections import Counter\nfrom concurrent.futures import ThreadPoolExecutor\n")
rep("import json\nfrom pathlib import Path\nimport subprocess\nimport sys\nimport time\n", "import json\nfrom pathlib import Path\nimport resource\nimport subprocess\nimport sys\nimport threading\nimport time\n")
rep("def lines(p):\n    return [json.loads(x) for x in p.read_text(encoding='utf-8').splitlines()]\n", '''def lines(p):
    with p.open(encoding='utf-8') as f:
        for x in f:
            yield json.loads(x)


class Memory:
    """smallest available host memory while a stage runs, sampled every two seconds"""
    def __enter__(self):
        self.low, self.start, self.stop = None, time.time(), threading.Event()
        self.thread = threading.Thread(target=self.watch, daemon=True)
        self.thread.start()
        return self

    def watch(self):
        while True:
            free = int(next(x for x in open('/proc/meminfo') if x.startswith('MemAvailable')).split()[1]) / 2 ** 20
            self.low = free if self.low is None else min(self.low, free)
            if self.stop.wait(2):
                return

    def __exit__(self, *_):
        self.stop.set()
        self.thread.join()

    def note(self, name):
        print('COST', name, json.dumps(dict(seconds=round(time.time() - self.start, 1), least_available_GiB=round(self.low, 1), largest_process_GiB=round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 2 ** 20, 2))), flush=True)


def order_docs(root, b10, **change):
    """Constructed investigation, owner disposition and ruling for an object-order receipt that is over the line."""
    doc = read(b10['path'])
    root.mkdir()
    inv = new(root / 'investigation.json', dict(dict(schema='cl1332-order-investigation-v1', b10_sha256=b10['sha256'], status='complete', cause_resolved=True, rules=dict(N1=True, N2=True, N3=True, N4=True), seed=doc['binding']['seed'],
              checkpoint_sha256=doc['binding']['checkpoint_sha256'], judgement_sha256='1' * 64, geometry_sha256='2' * 64, forward_sha256='3' * 64, cause_sha256='4' * 64, constructed=MOCK), **change.get('investigation', {})))
    owner = new(root / 'owner.json', dict(dict(b10_sha256=b10['sha256'], decision='include', owner='rehearsal', investigation_sha256=inv['sha256'], constructed=MOCK), **change.get('owner', {})))
    ruling = dict(dict(schema='cl1332-order-disposition-v1', b10_sha256=b10['sha256'], decision='include', reviewer='rehearsal', owner='rehearsal', rationale='constructed', investigation=inv, owner_disposition=owner, constructed=MOCK), **change.get('ruling', {}))
    return new(root / 'ruling.json', ruling)
''')
rep("def main(rootname, fdir, fsha, cdir, csha, fraw, craw):\n    root = ROOT / rootname\n", "def main(rootname, fdir, fsha, cdir, csha, fraw, craw, scale):\n    require(scale in ('small', 'full'), 'scale')\n    root = ROOT / rootname\n")
rep("    formal, cert = ledger_from(formal_ref, 'formal'), ledger_from(cert_ref, 'certificate')\n", "    formal, cert = ledger_from(formal_ref, 'formal'), ledger_from(cert_ref, 'certificate')\n    require((len(formal.windows) == 2915) == (scale == 'full'), 'scale and ledger do not belong together')\n    print('SCALE', scale, 'windows', len(formal.windows), 'actions', sum(len(m['actions']) for m in formal.windows), flush=True)\n")
rep("    receipts = {g: new(root / ('production_%s.json' % g), dict(gate=g, status='pass',", "    receipts = {g: new(root / ('production_%s.json' % g), dict(gate=g, status=dict(RANK='pass', B10='over_line')[g],")
rep("cache=CACHE, rehearsal_list=True)\n", "cache=CACHE, rehearsal_list=scale == 'small', order_decision=order_docs(root / 'order', receipts['B10']))\n")
rep("    rc, out, _ = invoke(root, 'A1', 'a1', cfg)\n", "    with Memory() as cost:\n        rc, out, _ = invoke(root, 'A1', 'a1', cfg)\n    cost.note('a1')\n")
rep("    rc, out, _ = invoke(root, 'F3', 'f3', cfg)\n", "    with Memory() as cost:\n        rc, out, _ = invoke(root, 'F3', 'f3', cfg)\n    cost.note('f3')\n")
rep("    packing = compare_ledgers(fdir, fsha, cdir, csha, root / 'packing')\n", "    with Memory() as cost:\n        packing = compare_ledgers(fdir, fsha, cdir, csha, root / 'packing')\n    cost.note('packing comparison')\n    print('PACKING_RECEIPT', file_sha(root / 'packing/RECEIPT.json'), flush=True)\n")
rep('''    def refused(label, req, mode='score'):
        log = file_sha(cfg['log'])
        rc, dest, err = invoke(root, 'refuse_' + label, mode, req, False)
        ok('R03 refused before the label file: ' + label, rc != 0 and file_sha(cfg['log']) == log and not dest.exists(), err[0][:140])
''', '''    waiting = []

    def refused(label, req, mode='score', why=''):
        waiting.append((label, deepcopy(req), mode, why))

    def run_refusals():
        log = file_sha(cfg['log'])
        with ThreadPoolExecutor(5) as pool:
            done = list(pool.map(lambda w: invoke(root, 'refuse_' + w[0], w[2], w[1], False), waiting))
        for (label, _, _, why), (rc, dest, err) in zip(waiting, done):
            ok('R03 refused before the label file: ' + label, rc != 0 and not dest.exists() and why in err[0], err[0][:140])
        ok('R03 the access log is untouched by the refusals', file_sha(cfg['log']) == log, '%d cases' % len(done))
''')
rep("            r = new(root / ('mock_%s_%s.json' % (g, label)), doc)\n            refused('%s_%s' % (g, label), bad(lambda d: d['receipts'].update({g: r})))\n    refused('a1_identity', bad(lambda d: d.update(identities_sha256='0' * 64)), 'f3')\n",
    '''            r = new(root / ('mock_%s_%s.json' % (g, label)), doc)
            # the disposition is rebuilt for the changed receipt, so that the check meant here is the one that refuses
            own = {} if g == 'RANK' else dict(order_decision=order_docs(root / ('order_for_' + label), r))
            refused('%s_%s' % (g, label), bad(lambda d: (d['receipts'].update({g: r}), d.update(own))))
    refused('a1_identity', bad(lambda d: d.update(identities_sha256='0' * 64)), 'f3')
    b10 = good['receipts']['B10']
    refused('order_without_disposition', bad(lambda d: d.pop('order_decision')), why='needs the investigation and the owner disposition')
    refused('order_without_disposition_f3', bad(lambda d: d.pop('order_decision')), 'f3', why='needs the investigation and the owner disposition')
    unsettled, unowned, unbound = 'does not resolve the cause', 'identity or ownership is incomplete', 'does not bind this receipt'
    for label, kw, why in (('cause_open', dict(investigation=dict(cause_resolved=False)), unsettled), ('rule_failed', dict(investigation=dict(rules=dict(N1=True, N2=True, N3=False, N4=True))), unsettled),
                           ('investigation_unfinished', dict(investigation=dict(status='running')), unsettled), ('investigation_other_seed', dict(investigation=dict(seed=20261099)), unsettled),
                           ('investigation_without_evidence', dict(investigation=dict(forward_sha256=None)), unsettled), ('no_owner_name', dict(ruling=dict(owner=' ')), unowned), ('no_reviewer', dict(ruling=dict(reviewer='')), unowned),
                           ('ruling_exclude', dict(ruling=dict(decision='exclude')), unowned), ('ruling_other_receipt', dict(ruling=dict(b10_sha256='0' * 64)), unowned), ('owner_exclude', dict(owner=dict(decision='exclude')), unbound),
                           ('owner_other_receipt', dict(owner=dict(b10_sha256='0' * 64)), unbound), ('owner_other_investigation', dict(owner=dict(investigation_sha256='0' * 64)), unbound), ('owner_other_name', dict(owner=dict(owner='somebody else')), unbound)):
        dec = order_docs(root / ('order_' + label), b10, **kw)
        refused('order_' + label, bad(lambda d: d.update(order_decision=dec)), why=why)
    refused('order_ruling_digest', bad(lambda d: d['order_decision'].update(sha256='0' * 64)))
    passed = new(root / 'mock_B10_passed.json', dict(read(b10['path']), status='pass'))
    refused('order_disposition_for_a_pass', bad(lambda d: (d['receipts'].update(B10=passed), d.update(order_decision=order_docs(root / 'order_for_pass', passed)))), why='was given for a receipt that passed')
    with Memory() as cost:
        run_refusals()
    cost.note('refusals')
''')
rep("    rc, base, err = invoke(root, 'normal', 'score', good)\n", "    with Memory() as cost:\n        rc, base, err = invoke(root, 'normal', 'score', good)\n    cost.note('scoring, both ledgers')\n")
rep("truth.__getitem__, 25)\n", "truth.__getitem__, 25 if scale == 'small' else 401)\n")
rep("facts['checked'] > 0 and facts['switched'] > 0,", "facts['checked'] > 0 and facts['switched'] > 0 and facts['endpoint_checked'] == facts['checked'],")
a, b = s.index("    ok('R10 one score row"), s.index("    for fault, marker in (")
s = s[:a] + '''    kept_rows, seen, native, extra = Counter(), set(), [], Counter()

    def keys(o):
        for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else ()):
            keys(v)
        if isinstance(o, dict):
            seen.update(o)
    for p in sorted(base.rglob('*.json*')):
        name = p.relative_to(base).as_posix()
        for o in ([read(p)] if p.suffix == '.json' else lines(p)):
            kept_rows[name] += 1
            keys(o)
            if name.endswith('ACTIONS.jsonl'):
                extra[name] += set(o.get('descriptive', {})) == {'top1_endpoint_3s_mm'}
                if name == 'formal/ACTIONS.jsonl' and o['action']['kind'] == 'S0':
                    native.append((o['losses']['top1_ade_mm'], o['descriptive']['top1_endpoint_3s_mm']))
    ok('R10 one score row and one radius row per action', all(kept_rows[n] == total for n in ('formal/ACTIONS.jsonl', 'certificate/ACTIONS.jsonl', 'FORMAL_RADII.jsonl', 'CERTIFICATE_RADII.jsonl')), str(total))
    offset = [1000 * np.hypot(0.3 * ((k % 5) - 2), 0.2 * ((k % 3) - 1)) for k in range(len(native))]
    ok('R11 native loss equals the constructed offset', len(native) == len(formal.windows) and max(abs(x - o * np.mean(np.arange(1, 31) / 30)) for (x, _), o in zip(native, offset)) < 0.02)
    ok('R11 native endpoint error equals the constructed offset at 3.0 s', max(abs(y - o) for (_, y), o in zip(native, offset)) < 0.02)
    forbidden = {'center_gt_trajs', 'center_gt_trajs_mask', 'history_xy', 'coordinates', 'trajectory', 'trajectories', 'per_mode_ade_mm', 'R_geom_mm', 'R_switch_mm', 'probs', 'probabilities'}
    ok('R12 no coordinates and no per-query losses in the outputs', not seen & forbidden, str(sorted(seen & forbidden)))
    said = [read(base / r / 'RECEIPT.json').get('descriptive_fields', {}) for r in ('formal', 'certificate')]
    ok('R17 one descriptive number per action, named as such in both receipts', extra['formal/ACTIONS.jsonl'] == extra['certificate/ACTIONS.jsonl'] == total and all(set(x) == {'top1_endpoint_3s_mm'} and x['top1_endpoint_3s_mm'].startswith('描述用') for x in said))
    if scale == 'full':
        return finish()
''' + s[b:]
rep("            w = {r['window_id']: r for r in lines(dest / 'formal/WINDOWS.jsonl')}\n", "            w = {r['window_id']: r for r in lines(dest / 'formal/WINDOWS.jsonl')}\n")
rep("    bad_rows = [n for n, c in DONE if not c]\n    print('REHEARSAL', 'PASS' if not bad_rows else 'FAIL', '%d/%d' % (len(DONE) - len(bad_rows), len(DONE)), bad_rows, flush=True)\n    return 0 if not bad_rows else 1\n",
    "    return finish()\n\n\ndef finish():\n    bad_rows = [n for n, c in DONE if not c]\n    print('REHEARSAL', 'PASS' if not bad_rows else 'FAIL', '%d/%d' % (len(DONE) - len(bad_rows), len(DONE)), bad_rows, flush=True)\n    return 0 if not bad_rows else 1\n")
rep("    sys.exit(main(*sys.argv[1:8]))\n", "    sys.exit(main(*sys.argv[1:9]))\n")
compile(s, 'rehearse_mtr.py', 'exec')
(H / 'rehearse_mtr.py').write_bytes(s.encode('utf-8'))
print(hashlib.sha256(s.encode('utf-8')).hexdigest(), 'rehearse_mtr.py')
