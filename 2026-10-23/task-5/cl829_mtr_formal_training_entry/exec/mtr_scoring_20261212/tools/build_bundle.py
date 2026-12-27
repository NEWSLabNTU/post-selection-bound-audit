"""Derive the MTR F3-and-scoring bundle from the accepted Wayformer seed-07 bundle (CL1001 records/bundle_s07).
Every changed file is either replaced by a file in new/ or edited by the exact replacements in TABLE; everything else is copied unchanged.
usage: python -B build_bundle.py OUT_DIR SEED CHECKPOINT_SHA256 FORMAL_INDEX_SHA256|none   writes OUT_DIR/candidate_01/..., OUT_DIR/DIFF_vs_wayformer_s07.diff, OUT_DIR/BUILD.json"""
import difflib
import hashlib
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
T5 = H.parents[2]
B = T5 / 'cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s07'
PLAN = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
sha = lambda b: hashlib.sha256(b).hexdigest()

LOSS_OLD = '''    return dict(top1=int(top1), top1_ade_mm=per_mode[top1], minade_mm=min(per_mode),
                weighted_ade_mm=fsum(float(p) * mode_ade for p, mode_ade in zip(probability, per_mode)),
                per_mode_ade_mm=per_mode)
'''
LOSS_NEW = '''    # MTR: minADE over the six kept queries, the weighted loss over all 64 without renormalisation.  per_mode stays in memory;
    # the stored row keeps the aggregates and, for a replacement whose winner changed, the ADE of the native winner (plan v2 section 7 item 3).
    return dict(top1=int(top1), top1_ade_mm=per_mode[top1], minade_mm=min(per_mode[int(m)] for m in kept),
                weighted_ade_mm=fsum(float(p) * mode_ade for p, mode_ade in zip(probability, per_mode))), per_mode
'''
BINDING = '''"""What this bundle is bound to.  FORMAL stays None until the production formal ledger of this seed is released; dev scoring is refused then."""
from pathlib import Path

SEED = %d
CHECKPOINT = %r
FORMAL = %r
PLAN_SHA = %r
ROOT = Path('/home/thsxw/cl829_mtr_scoring/rehearsal_s%02d')
'''
MODES_OLD = '''    per_mode = [
        1000.0 * fsum(np.linalg.norm(mode - gt, axis=1).tolist()) / FRAMES
        for mode in trajectory
    ]
'''
MODES_NEW = '''    # One norm call over all queries: the same element operations as one call per query (test_scoring_units.py compares the bytes).
    per_mode = [1000.0 * fsum(row) / FRAMES for row in np.linalg.norm(trajectory - gt, axis=2).tolist()]
'''
RADII_NEW = '''_FORK = {}


def _radius_window(task):
    """One window in a forked worker; returns the finished lines."""
    i, start, size = task
    ledger, scores, saved_labels = _FORK['job']
    meta = ledger.windows[i]
    gt = saved_labels[meta['window_id']]
    with (scores / 'ACTIONS.jsonl').open('rb') as source:
        source.seek(start)
        lines = source.read(size).splitlines()
    prediction = ledger.read_predictions(meta)
    t, p, top = prediction
    out = []
    for line, trajectory, probability, kept, action, digest in zip(lines, t, p, prediction.kept, meta['actions'], meta['input_sha256']):
        row = json.loads(line)
        if (row['window_id'] != meta['window_id'] or row['action'] != action
                or row['input_sha256'] != digest):
            raise ValueError('radius action identities disagree with the stored scores')
        radii = action_radii(trajectory[:, :FRAMES, :2], probability, gt, row['losses'], kept, int(top[0]))
        out.append(canonical(dict(window_id=row['window_id'], action=action, input_sha256=digest, losses=row['losses'], radii_mm=radii)))
    return b'\\n'.join(out) + b'\\n'


def write_radii(ledger, scores, path, saved_labels):
    """Same rows and order as the registered writer; windows are computed in RADIUS_WORKERS forked processes."""
    scores = Path(scores)
    receipt = json_read(scores / 'RECEIPT.json')
    if file_sha(scores / 'ACTIONS.jsonl') != receipt['actions_sha256'] or receipt['ledger_sha256'] != ledger.sha256:
        raise ValueError('radius source does not match its scoring receipt')
    tasks = []
    with (scores / 'ACTIONS.jsonl').open('rb') as source:
        for i, meta in enumerate(ledger.windows):
            if saved_labels[meta['window_id']] is None:
                continue
            start = source.tell()
            for _ in meta['actions']:
                if not source.readline():
                    raise ValueError('radius source has too few action rows')
            tasks.append((i, start, source.tell() - start))
        if source.readline():
            raise ValueError('radius source has excess action rows')
    _FORK['job'] = (ledger, scores, saved_labels)
    with Path(path).open('xb') as output, multiprocessing.get_context('fork').Pool(RADIUS_WORKERS) as pool:
        for block in pool.imap(_radius_window, tasks):
            output.write(block)
        output.flush()
        os.fsync(output.fileno())
'''
EDIT = {
    'wfledger/scoring.py': [
        (MODES_OLD, MODES_NEW),
        ('import json\nfrom math import fsum\n', 'import json\nimport multiprocessing\nimport os\nfrom math import fsum\n'),
        ('from .storage import file_sha, json_new,', 'from .storage import canonical, file_sha, json_new,'),
        ("T6_TOL_MM = 1e-6\n", "T6_TOL_MM = 1e-6\nRADIUS_WORKERS = 16\n"),
        ('def loss_row(trajectory, probability, gt, top1):\n', 'def loss_row(trajectory, probability, gt, top1, kept):\n'),
        (LOSS_OLD, LOSS_NEW),
        ("    losses = [loss_row(t, p, gt, m) for t, p, m in zip(trajectory, probability, top1)]\n    base = losses[0]\n",
         "    scored = [loss_row(t, p, gt, m, k) for t, p, m, k in zip(trajectory, probability, top1, prediction.kept)]\n"
         "    losses, per_query = [s[0] for s in scored], [s[1] for s in scored]\n    base = losses[0]\n"),
        ("    for action, input_sha, loss in zip(meta['actions'], meta['input_sha256'], losses):\n", "    for action, input_sha, loss, query in zip(meta['actions'], meta['input_sha256'], losses, per_query):\n"),
        ("        geometric = base['top1_ade_mm'] - loss['per_mode_ade_mm'][base_mode]\n        switch = loss['per_mode_ade_mm'][base_mode] - loss['top1_ade_mm']\n",
         "        geometric = base['top1_ade_mm'] - query[base_mode]\n        switch = query[base_mode] - loss['top1_ade_mm']\n"),
        ("        row = dict(window_id=meta['window_id'], action=action, input_sha256=input_sha, losses=loss,\n                   gains=gains, R_geom_mm=geometric, R_switch_mm=switch)\n",
         "        row = dict(window_id=meta['window_id'], action=action, input_sha256=input_sha, losses=loss, gains=gains)\n"
         "        if action['kind'] == 'R' and loss['top1'] != base_mode:\n            loss['native_winner_ade_mm'] = query[base_mode]\n"),
    ],
    'registered_scores.py': [
        ('"""Wayformer scoring adapter. The registered package is imported read-only."""', '"""MTR scoring adapter. The registered package is imported read-only."""'),
        ("    losses = [registered.loss_row(t, p, gt, m) for t, p, m in zip(trajectory, probability, top1)]\n",
         "    scored = [registered.loss_row(t, p, gt, m, k) for t, p, m, k in zip(trajectory, probability, top1, prediction.kept)]\n"
         "    losses, per_query = [s[0] for s in scored], [s[1] for s in scored]\n"),
        ("    for action, input_sha, loss in zip(meta['actions'], meta['input_sha256'], losses):\n", "    for action, input_sha, loss, query in zip(meta['actions'], meta['input_sha256'], losses, per_query):\n"),
        ("        geometric = base['top1_ade_mm'] - loss['per_mode_ade_mm'][base_mode]\n        switch = loss['per_mode_ade_mm'][base_mode] - loss['top1_ade_mm']\n",
         "        geometric = base['top1_ade_mm'] - query[base_mode]\n        switch = query[base_mode] - loss['top1_ade_mm']\n"),
        ("                   losses=loss, gains=gains, R_geom_mm=geometric, R_switch_mm=switch)\n",
         "                   losses=loss, gains=gains)\n        if action['kind'] == 'R' and loss['top1'] != base_mode:\n            loss['native_winner_ade_mm'] = query[base_mode]\n"),
    ],
    'f3_inputs.py': [
        ('"""Use CL149\'s identity, reference and scorer interfaces with Wayformer S0/history."""', '"""Use CL149\'s identity, reference and scorer interfaces with MTR S0 and the same native history."""'),
        ("def load_sources(bindings):\n",
         "def six_kept(trajectory, probability, top1, kept):\n"
         "    \"\"\"The scorer takes six trajectories: the six kept queries in ascending query order, so its first-maximum rule gives the registered Top-1.\"\"\"\n"
         "    order = np.sort(np.asarray(kept))\n"
         "    require(int(order[int(np.argmax(probability[order]))]) == int(top1), 'registered Top-1 is not among the kept queries at a tie')\n"
         "    return dict(trajectories=trajectory[order][:, :, :2].copy(), probabilities=probability[order].copy())\n\n\n"
         "def load_sources(bindings):\n"),
        ("        trajectory, probability, _ = ledger.read_predictions(meta)\n        outputs[ident] = dict(trajectories=trajectory[0, :, :, :2].copy(), probabilities=probability[0].copy())\n",
         "        prediction = ledger.read_predictions(meta)\n        trajectory, probability, top1 = prediction\n        outputs[ident] = six_kept(trajectory[0], probability[0], top1[0], prediction.kept[0])\n"),
    ],
    'preconditions.py': [
        ("from f3_inputs import require\n", "from f3_inputs import require\nfrom mtr_binding import SEED\n"),
        ('binding = dict(seed=20261007,', 'binding = dict(seed=SEED,'),
    ],
    'access_io.py': [
        ("from f3_inputs import require\n", "from f3_inputs import require\nfrom mtr_binding import PLAN_SHA, ROOT, SEED\n"),
        ("ROOT = Path('/home/thsxw/cl812_s07_rehearsal_01')\nPLAN_SHA = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'\n", ''),
        ("'wrong Wayformer registration'", "'wrong MTR registration'"),
        ('条（CL812，{purpose}）', '条（CL829 MTR，{purpose}）'),
        ("require(unlock.get('seed') == 20261007, 'wrong unlock seed')", "require(unlock.get('seed') == SEED, 'wrong unlock seed')"),
    ],
    'rehearsal_faults.py': [
        ("        t, p, top = ledger.read_predictions(meta)\n        if meta['window_id'] != wid:\n            return t, p, top\n",
         "        prediction = ledger.read_predictions(meta)\n        if meta['window_id'] != wid:\n            return prediction\n        t, p, top = prediction\n"),
        ("            raise ValueError('unknown numerical fault')\n        return t, p, top\n",
         "            raise ValueError('unknown numerical fault')\n        changed = type(prediction)((t, p, top))\n        changed.kept = prediction.kept\n        return changed\n"),
    ],
    'scoring_entries.py': [
        ("from registered_scores import Labels, ScoreFiles\n", "from registered_scores import Labels, ScoreFiles\nfrom mtr_binding import CHECKPOINT, FORMAL, SEED\n"),
    ],
}
NEW = {'wfledger/ledger.py': 'ledger.py', 'wfledger/radii.py': 'radii.py', 'rehearse_mtr.py': 'rehearse_mtr.py', 'index_mtr_ledger.py': 'index_mtr_ledger.py', 'oracle_mtr.py': 'oracle_mtr.py'}
DROP = {'wfledger/adapter.py', 'wfledger/preflight.py', 'rehearse.py', 'verify_pair.py', 'final_relay_check.py', 'candidate_manifest.json'}


def main():
    out, seed, checkpoint, formal = Path(sys.argv[1]).resolve(), int(sys.argv[2]), sys.argv[3], None if sys.argv[4] == 'none' else sys.argv[4]
    if seed not in (20261006, 20261007, 20261008) or len(checkpoint) != 64 or (formal and len(formal) != 64):
        sys.exit('seed, checkpoint or formal digest')
    (out / 'candidate_01').mkdir(parents=True)
    src = {str(p.relative_to(B / 'candidate_01')).replace('\\', '/'): p.read_bytes() for p in sorted((B / 'candidate_01').rglob('*')) if p.is_file()}
    src = {n: b for n, b in src.items() if not n.startswith(('paired/', 'pair_cache/')) and '__pycache__' not in n}
    for n in ('registered_scores.py', 'scoring_entries.py'):                    # the scoring step ran with these two later files
        src[n] = (B / 'score_mask_01' / n).read_bytes()
    entry = src['scoring_entries.py'].decode()
    a = entry.index("        require(req['split']=='dev' and")
    b = entry.index("    elif mode=='a1':")
    EDIT['scoring_entries.py'].append((entry[a:b], "        require(FORMAL is not None, 'no formal ledger of seed %d has been released to this bundle' % SEED)\n"
                                                   "        require(req['split']=='dev' and formal.header['model']['checkpoint_sha256'] == CHECKPOINT\n"
                                                   "                and formal.sha256==FORMAL, 'production requires the released formal ledger and checkpoint of seed %d' % SEED)\n"))
    made, log, diff = {}, [], []
    for n, raw in src.items():
        if n in DROP:
            log.append({'file': n, 'what': 'dropped'})
            continue
        new = raw
        if n in NEW:
            new = (H / 'new' / NEW[n]).read_bytes()
        for old, rep in EDIT.get(n, []):
            text = new.decode()
            if text.count(old) != 1:
                sys.exit('replacement count %d in %s: %r' % (text.count(old), n, old[:80]))
            new = text.replace(old, rep).encode()
        made[n] = new
        log.append({'file': n, 'what': 'unchanged' if new == raw else 'replaced' if n in NEW else 'edited', 'from': sha(raw), 'to': sha(new)})
        if new != raw:
            diff += difflib.unified_diff(raw.decode().splitlines(True), new.decode().splitlines(True), 'wayformer_s07/' + n, 'mtr/' + n, n=1)
    for n, local in NEW.items():
        if n not in made:
            made[n] = (H / 'new' / local).read_bytes()
            log.append({'file': n, 'what': 'added', 'to': sha(made[n])})
    made['mtr_binding.py'] = (BINDING % (seed, checkpoint, formal, PLAN, seed % 100)).encode()
    log.append({'file': 'mtr_binding.py', 'what': 'generated', 'to': sha(made['mtr_binding.py'])})
    old = src['wfledger/scoring.py'].decode()
    body = old[old.index('def write_radii('):old.index('def radius_stage(')]
    text = made['wfledger/scoring.py'].decode()
    assert text.count(body) == 1
    made['wfledger/scoring.py'] = text.replace(body, RADII_NEW + '\n\n').encode()
    diff += difflib.unified_diff(body.splitlines(True), (RADII_NEW + '\n\n').splitlines(True), 'wayformer_s07/wfledger/scoring.py:write_radii', 'mtr/wfledger/scoring.py:write_radii', n=1)
    for n, b in made.items():
        assert b'\r' not in b or b == src.get(n), n
        if n.endswith('.py'):
            compile(b, n, 'exec')
        p = out / 'candidate_01' / n
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
    (out / 'candidate_01' / 'candidate_manifest.json').write_bytes(json.dumps({n: sha(b) for n, b in sorted(made.items())}, sort_keys=True).encode())
    (out / 'DIFF_vs_wayformer_s07.diff').write_bytes(''.join(diff).encode())
    (out / 'BUILD.json').write_bytes((json.dumps({'source': str(B), 'plan_sha256': PLAN, 'files': log}, indent=1, sort_keys=True) + '\n').encode())
    for r in log:
        print(r['what'], r['file'])


if __name__ == '__main__':
    main()
