"""Rehearse the MTR F3-and-scoring entries on 241 with constructed labels.  No real label is opened: the label H5 is written here from the
model's own native Top-1 forecast plus a fixed offset.  Every stage is started through the normal CLI (scoring_entries.py a1 | f3 | score).
The object-order receipt has the real form, over the line with a disposition.  small: a ledger of a few windows, all cases.  full: the whole ledger on the registered
evaluation list, one complete scoring and every case that must be refused before the label file; the damage cases R13-R16 belong to small.
usage: python -B rehearse_mtr.py ROOTNAME FORMAL_INDEX FORMAL_SHA CERT_INDEX CERT_SHA FORMAL_RAW_SHA CERT_RAW_SHA small|full"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import resource
import subprocess
import sys
import threading
import time

import h5py
import numpy as np
from wfledger.packing import compare_ledgers
from wfledger.storage import canonical, digest, file_sha, json_new
from access_io import REAL_H5, ROOT
from f3_inputs import load_sources, require
from mtr_binding import SEED
from oracle_mtr import check as oracle
from preconditions import ledger_from, window_set_sha256

BUNDLE = Path(__file__).resolve().parent
F3_INPUTS = BUNDLE / 'S03_INPUTS.json'
CACHE = '/home/thsxw/cl788/full01_20261130_s05/full/cache'
MOCK = 'constructed for rehearsal only'
DONE = []


def ref(p):
    return dict(path=str(p), sha256=file_sha(p))


def new(p, value):
    json_new(p, value)
    return ref(p)


def read(p):
    return json.loads(Path(p).read_bytes())


def ok(name, condition, note=''):
    DONE.append((name, bool(condition)))
    print('PASS' if condition else 'FAIL', name, note, flush=True)


def invoke(root, name, mode, req, success=True):
    req = deepcopy(req)
    req['destination'], req['backup'] = str(root / (name + '.primary')), str(root / (name + '.backup'))
    request = new(root / (name + '.request.json'), req)
    t = time.time()
    r = subprocess.run([sys.executable, '-B', str(BUNDLE / 'scoring_entries.py'), mode, request['path'], request['sha256']], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    json_new(root / (name + '.launch.json'), dict(request=request, mode=mode, rc=r.returncode, expected_success=success, seconds=round(time.time() - t, 1), stdout=r.stdout.decode(), stderr=r.stderr.decode()))
    if success != (r.returncode == 0):
        print(r.stderr.decode()[-1500:], flush=True)
    return r.returncode, Path(req['destination']), r.stderr.decode().strip().splitlines()[-1:] or ['']


def labels(ledger, manifest, lookup, path):
    """Constructed labels: native Top-1 forecast of S0 plus an offset that grows with time, different per window."""
    groups = {}
    with h5py.File(path, 'x') as h:
        for k, meta in enumerate(ledger.windows):
            key = meta['key']
            groups[meta['window_id']] = lookup[str(manifest[key['recording_id'], key['anchor_us']]['scenario_id']), key['center_id']]
            t, p, top = ledger.read_predictions(meta)
            coords = np.zeros((60, 4), dtype=np.float32)
            s = np.arange(1, 61, dtype=np.float32) / 30
            coords[:30, :2] = t[0, top[0]]
            coords[:, 0] += s * np.float32(0.3 * ((k % 5) - 2))
            coords[:, 1] += s * np.float32(0.2 * ((k % 3) - 1))
            g = h.create_group(groups[meta['window_id']])
            g.create_dataset('center_gt_trajs', data=coords)
            g.create_dataset('center_gt_trajs_mask', data=np.ones(60, dtype=bool))
    return groups


def disposition(root, pack_dir, formal, cert, **change):
    """Constructed investigation, owner disposition and ruling for a packing comparison that is above the coordinate line."""
    pack = ref(pack_dir / 'RECEIPT.json')
    doc = read(pack['path'])
    root.mkdir()
    inv = new(root / 'review.json', dict({'status': 'complete', 'packing_sha256': pack['sha256'], 'cause_resolved': True, 'constructed': MOCK}, **change.get('review', {})))
    owner = new(root / 'owner.json', dict(owner='rehearsal', comparison='include', packing_sha256=pack['sha256'], investigation_sha256=inv['sha256'], constructed=MOCK))
    ruling = dict(schema='cl788-packing-disposition-v1', packing_sha256=pack['sha256'], formal_sha256=formal.sha256, certificate_sha256=cert.sha256, differences_sha256=doc['differences_sha256'],
                  comparison='include', reviewer='rehearsal', owner='rehearsal', rationale='constructed', investigation=inv, owner_disposition=owner)
    for k in change.get('drop', ()):
        del ruling[k]
    decision = new(root / 'decision.json', ruling)
    settled = new(root / 'settled.json', dict(status='settled', comparison='include', decision_sha256=decision['sha256'], packing_sha256=pack['sha256']))
    return pack, decision, settled


def files(p):
    return {n: file_sha(p / n) for n in ('RECEIPT.json', 'ACTIONS.jsonl', 'WINDOWS.jsonl')}


def lines(p):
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


def main(rootname, fdir, fsha, cdir, csha, fraw, craw, scale):
    require(scale in ('small', 'full'), 'scale')
    root = ROOT / rootname
    require(root.parent == ROOT, 'invalid root name')
    ROOT.mkdir(exist_ok=True)
    root.mkdir()
    formal_ref, cert_ref = dict(path=fdir, sha256=fsha), dict(path=cdir, sha256=csha)
    formal, cert = ledger_from(formal_ref, 'formal'), ledger_from(cert_ref, 'certificate')
    require((len(formal.windows) == 2915) == (scale == 'full'), 'scale and ledger do not belong together')
    print('SCALE', scale, 'windows', len(formal.windows), 'actions', sum(len(m['actions']) for m in formal.windows), flush=True)
    (root / 'ACCESS_LOG.md').write_bytes((BUNDLE / 'log-format.md').read_bytes())
    inputs = read(F3_INPUTS)
    _, _, _, _, manifest = load_sources(inputs)
    prov = read(BUNDLE / 'dev_bindings.json')['provenance']
    require(file_sha(prov['path']) == prov['sha256'], 'group mapping provenance differs')
    lookup = {}
    with open(prov['path'], encoding='utf-8') as f:
        for line in f:
            r = json.loads(line)
            require(lookup.setdefault((str(r['scenario_id']), str(r['center_objects_id'])), r['group_name']) == r['group_name'], 'ambiguous provenance group')
    groups = labels(formal, manifest, lookup, root / 'synthetic.h5')
    with h5py.File(root / 'synthetic.h5', 'r') as h:
        truth = {w: h[g]['center_gt_trajs'][:30, :2] for w, g in groups.items()}
    reg = new(root / 'synthetic_registration.json', dict(purpose='constructed MTR scoring rehearsal'))
    unlock = {p: new(root / (p + '.unlock.json'), dict(registration_sha256=reg['sha256'], registration_path=reg['path'], purpose=p, phrase='DEV-UNBLIND:%s:%s' % (p, reg['sha256']), constructed=True))
              for p in ('minimum_usability_gate', 'scoring')}
    ws = window_set_sha256(formal)
    binding = dict(seed=SEED, checkpoint_sha256=formal.header['model']['checkpoint_sha256'], formal_sha256=fsha, cache_sha256=formal.header['cache_sha256'], input_window_set_sha256=ws, code_sha256=file_sha(BUNDLE / 'run_cl807.py'))
    counts = dict(Counter(a['kind'] for m in formal.windows for a in m['actions']))
    receipts = {g: new(root / ('production_%s.json' % g), dict(gate=g, status=dict(RANK='pass', B10='over_line')[g], binding=binding, window_set_sha256=ws, scope='production', evidence=e, constructed=MOCK))
                for g, e in (('RANK', counts), ('B10', dict(informative=1, order_sha256=digest(b'synthetic order'), raw_sha256=digest(b'synthetic raw'))))}
    cfg = dict(split='synthetic', run_root=str(root), formal=formal_ref, unlocks=unlock, receipts=receipts, h5_path=str(root / 'synthetic.h5'), h5_sha256=file_sha(root / 'synthetic.h5'), log=str(root / 'ACCESS_LOG.md'),
               groups=new(root / 'groups.json', groups), f3_inputs=ref(F3_INPUTS), cache=CACHE, rehearsal_list=scale == 'small', order_decision=order_docs(root / 'order', receipts['B10']))

    with Memory() as cost:
        rc, out, _ = invoke(root, 'A1', 'a1', cfg)
    cost.note('a1')
    ok('R01 a1', rc == 0)
    cfg.update(a1=ref(out / 'A1.json'), identities_sha256=read(out / 'A1.json')['identities_sha256'])
    with Memory() as cost:
        rc, out, _ = invoke(root, 'F3', 'f3', cfg)
    cost.note('f3')
    f3 = read(out / 'F3.json')
    ok('R02 f3 runs and its comparisons are computable', rc == 0 and all(c['computable'] for c in f3['comparisons'].values()), json.dumps(f3['comparisons'], sort_keys=True)[:400])
    cfg['receipts']['F3'] = ref(out / 'F3.json') if f3['passed'] else new(root / 'F3_constructed.json', dict(f3, passed=True, constructed=MOCK))
    print('F3 passed on constructed labels:', f3['passed'], flush=True)

    with Memory() as cost:
        packing = compare_ledgers(fdir, fsha, cdir, csha, root / 'packing')
    cost.note('packing comparison')
    print('PACKING_RECEIPT', file_sha(root / 'packing/RECEIPT.json'), flush=True)
    print('PACKING', json.dumps(packing, sort_keys=True), flush=True)
    good = deepcopy(cfg)
    good['certificate'] = cert_ref
    if packing['status'] == 'ready':
        good['packing'] = ref(root / 'packing/RECEIPT.json')
        good['receipts']['disposition'] = new(root / 'settled.json', dict(status='settled', comparison='include', decision_sha256=None, packing_sha256=good['packing']['sha256']))
    else:
        good['packing'], good['decision'], good['receipts']['disposition'] = disposition(root / 'ruling', root / 'packing', formal, cert)

    waiting = []

    def refused(label, req, mode='score', why=''):
        waiting.append((label, deepcopy(req), mode, why))

    def run_refusals():
        log = file_sha(cfg['log'])
        with ThreadPoolExecutor(5) as pool:
            done = list(pool.map(lambda w: invoke(root, 'refuse_' + w[0], w[2], w[1], False), waiting))
        for (label, _, _, why), (rc, dest, err) in zip(waiting, done):
            ok('R03 refused before the label file: ' + label, rc != 0 and not dest.exists() and why in err[0], err[0][:140])
        ok('R03 the access log is untouched by the refusals', file_sha(cfg['log']) == log, '%d cases' % len(done))

    bad = lambda f: (lambda d: (f(d), d)[1])(deepcopy(good))
    if packing['status'] != 'ready':
        refused('hold_without_ruling', bad(lambda d: d.pop('decision')))
        for label, kw in (('cause_not_resolved', dict(review=dict(cause_resolved=False))), ('no_owner', dict(drop=('owner_disposition',)))):
            p, dec, settled = disposition(root / ('ruling_' + label), root / 'packing', formal, cert, **kw)
            refused(label, bad(lambda d: (d.update(decision=dec), d['receipts'].update(disposition=settled))))
    real_f3 = read(good['receipts']['F3']['path'])
    for label, change in (('f3_not_passed', dict(passed=False)), ('f3_other_ledger', dict(formal_sha256='0' * 64)), ('f3_other_identities', dict(identities_sha256='0' * 64))):
        r = new(root / ('mock_%s.json' % label), dict(real_f3, constructed=MOCK, **change))
        refused(label, bad(lambda d: d['receipts'].update(F3=r)))
    refused('real_h5_path', bad(lambda d: d.update(h5_path=str(REAL_H5))))
    for field in ('formal', 'certificate', 'packing'):
        refused('digest_' + field, bad(lambda d: d[field].update(sha256='0' * 64)))
    for g in ('RANK', 'B10'):
        for label, f in (('scope', lambda d: d.update(scope='rehearsal')), ('seed', lambda d: d['binding'].update(seed=20261099)), ('checkpoint', lambda d: d['binding'].update(checkpoint_sha256='0' * 64)), ('status', lambda d: d.update(status='hold'))):
            doc = read(good['receipts'][g]['path'])
            f(doc)
            r = new(root / ('mock_%s_%s.json' % (g, label)), doc)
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

    wids = sorted(r['window_id'] for r in formal.windows)
    with Memory() as cost:
        rc, base, err = invoke(root, 'normal', 'score', good)
    cost.note('scoring, both ledgers')
    ok('R04 scoring runs', rc == 0, err[0][:200])
    expected, cexpected = files(base / 'formal'), files(base / 'certificate')
    reads = read(base / 'READ_COUNTS.json')
    ok('R05 every label window read once', reads['windows'] == wids and reads['count'] == len(wids))
    ok('R06 backup equals primary', files(root / 'normal.backup/formal') == expected and files(root / 'normal.backup/certificate') == cexpected)
    stages = [r['stage'] for r in lines(base / 'ORDER.jsonl')]
    ok('R07 formal committed before the certificate', stages == ['formal_committed', 'formal_radii_completed', 'certificate_committed', 'certificate_f3_committed'], str(stages))
    ok('R08 radii stages passed', all(read(base / (r + '_RADII_RECEIPT.json'))['status'] == 'passed' for r in ('FORMAL', 'CERTIFICATE')))
    for role, d, raw in (('formal', fdir, fraw), ('certificate', cdir, craw)):
        facts = oracle(Path(d).parent, raw, base / role, base / (role.upper() + '_RADII.jsonl'), truth.__getitem__, 25 if scale == 'small' else 401)
        ok('R09 independent recomputation, ' + role, facts['checked'] > 0 and facts['switched'] > 0 and facts['endpoint_checked'] == facts['checked'], json.dumps(facts, sort_keys=True))
    total = sum(len(m['actions']) for m in formal.windows)
    kept_rows, seen, native, extra = Counter(), set(), [], Counter()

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
    for fault, marker in (('certificate_read', 'CERTIFICATE_FAILURE.json'), ('certificate_f3', 'CERTIFICATE_F3_FAILURE.json'), ('primary_write', None)):
        rc, dest, _ = invoke(root, fault, 'score', dict(good, fault=fault))
        where = dest if marker else root / (fault + '.backup')
        ok('R13 formal result survives: ' + fault, rc == 0 and files(where / 'formal') == expected and (marker is None or read(dest / marker)['status'] == 'failed'))
    wid = next(m['window_id'] for m in formal.windows if any(a['kind'] == 'R' for a in m['actions']))
    healthy = [x for x in (base / 'formal/ACTIONS.jsonl').read_bytes().splitlines() if json.loads(x)['window_id'] != wid]
    for fault, flag in (('T6', 'T6_exceeded'), ('decomposition', 'decomposition_exceeded')):
        rc, dest, _ = invoke(root, fault, 'score', dict(good, fault=fault, fault_window=wid))
        raw = (dest / 'formal/ACTIONS.jsonl').read_bytes().splitlines()
        mine = [json.loads(x) for x in raw if json.loads(x)['window_id'] == wid]
        ok('R14 residual flagged, other windows unchanged: ' + fault, rc == 0 and all(r.get('window_residual_exceeded') for r in mine) and any(r[flag] for r in mine)
           and [x for x in raw if json.loads(x)['window_id'] != wid] == healthy)
    for fault in ('nan', 'shape', 'mask'):
        v = ROOT / ('%s_%s' % (rootname, fault))
        v.mkdir()
        for n in ('synthetic.h5', 'synthetic_registration.json', 'ACCESS_LOG.md'):
            (v / n).write_bytes((root / n).read_bytes())
        req = deepcopy(good)
        req.update(run_root=str(v), log=str(v / 'ACCESS_LOG.md'), h5_path=str(v / 'synthetic.h5'))
        for p, old in good['unlocks'].items():
            req['unlocks'][p] = new(v / (p + '.unlock.json'), dict(read(old['path']), registration_path=str(v / 'synthetic_registration.json')))
        for k in ('F3', 'B10', 'RANK'):
            req['receipts'][k] = new(v / (k + '.json'), read(good['receipts'][k]['path']))
        with h5py.File(req['h5_path'], 'r+') as h:
            g = h[groups[wid]]
            if fault == 'nan':
                g['center_gt_trajs'][0, 0] = np.float32(np.nan)
            elif fault == 'mask':
                g['center_gt_trajs_mask'][7] = False
            else:
                del g['center_gt_trajs']
                g.create_dataset('center_gt_trajs', data=np.zeros((29, 4), dtype=np.float32))
        req['h5_sha256'] = file_sha(req['h5_path'])
        rc, dest, _ = invoke(v, fault, 'score', req)
        raw = (dest / 'formal/ACTIONS.jsonl').read_bytes().splitlines()
        receipt = read(dest / 'formal/RECEIPT.json')
        if fault == 'mask':
            w = {r['window_id']: r for r in lines(dest / 'formal/WINDOWS.jsonl')}
            good_case = receipt['status'] == 'passed' and w[wid]['scorable'] is False
        else:
            good_case = receipt['status'] == 'owner_disposition_required' and [r['window_id'] for r in read(dest / 'formal/INVALID_WINDOWS.json')] == [wid]
        ok('R15 damaged label window set aside, others unchanged: ' + fault, rc == 0 and good_case and raw == healthy)
    rc, dest, _ = invoke(root, 'digest_mismatch', 'score', dict(good, h5_sha256='0' * 64), False)
    a = read(dest / 'ACCESS.json')
    ok('R16 a label file with another digest is closed unread', rc != 0 and a['opened'] and not a['usable'] and not (dest / 'formal').exists() and read(dest / 'READ_COUNTS.json')['count'] == 0 if (dest / 'READ_COUNTS.json').exists()
       else rc != 0 and a['opened'] and not a['usable'] and not (dest / 'formal').exists())
    return finish()


def finish():
    bad_rows = [n for n, c in DONE if not c]
    print('REHEARSAL', 'PASS' if not bad_rows else 'FAIL', '%d/%d' % (len(DONE) - len(bad_rows), len(DONE)), bad_rows, flush=True)
    return 0 if not bad_rows else 1


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:9]))
