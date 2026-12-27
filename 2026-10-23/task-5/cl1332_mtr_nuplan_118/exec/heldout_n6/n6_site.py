"""The N6-start item inside the whole label join, on 241: every ninth development window (324), both packings, constructed labels.  Own folder; the chain's world is only read (hard links).
usage: python -B n6_site.py CHAIN_DIR LEDGERS OUT JOIN_R2 TRIAL_CODE"""
import hashlib
import json
import math
import os
import resource
import shutil
import subprocess
import sys
import time
from math import fsum
from pathlib import Path

import numpy as np

CHAIN, LEDGERS, OUT, R2, N6 = (Path(x) for x in sys.argv[1:6])
WORLD, SYSTEMS, STEP = CHAIN / 'world', (20261006, 20261007, 20261008), 9
t0, bad = time.time(), []
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def new(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as f:
        json.dump(value, f, sort_keys=True)
    return sha(path)


def check(name, ok, detail=''):
    print('%5.0f %s %s %s' % (time.time() - t0, 'PASS' if ok else 'FAIL', name, detail), flush=True)
    if not ok:
        bad.append(name)


OUT.mkdir()
world = json.loads((WORLD / 'standins.json').read_bytes())
for f in ('labels.h5', 'approval.md', 'delta.json'):
    os.link(WORLD / f, OUT / f)
shutil.copytree(WORLD / 'cache', OUT / 'cache')
truth = np.load(WORLD / 'oracle/truth.npz')
label = dict(zip(truth['window_id'].tolist(), truth['y'].astype(np.float64)))

# ---- a package and ledgers of every ninth window
source = WORLD / 'runs/good/package'
common = json.loads((source / 'common.json').read_bytes())
n = len(common['windows'])
pick = np.arange(0, n, STEP)
common['windows'] = [common['windows'][i] for i in pick]
wanted = {w['window_id'] for w in common['windows']}


def subset(name, index_dir, model):
    d, index_dir = OUT / 'ledgers' / name, Path(index_dir)
    (d / 'w').mkdir(parents=True)
    index, head = json.loads((index_dir / 'INDEX.json').read_bytes()), json.loads((index_dir / 'HEADER.json').read_bytes())
    index['windows'] = [w for w in index['windows'] if w['window_id'] in wanted]
    for w in index['windows']:
        os.link(index_dir.parent / w['file'], d / w['file'])
    head.update(scientific_ledger=False, model=dict(head['model'], **model))
    index['header_sha256'] = new(d / 'index/HEADER.json', head)
    return dict(index_dir=str(d / 'index'), index_sha256=new(d / 'index/INDEX.json', index)), index['windows']


standin = json.loads((Path(world['formal']['20261008']['index_dir']) / 'HEADER.json').read_bytes())['model']
formal, certificate, rows = {}, {}, {}
for s in SYSTEMS:
    formal[str(s)], rows['formal', s] = subset('formal_%d' % s, world['formal'][str(s)]['index_dir'], {})
    certificate[str(s)], rows['certificate', s] = subset('certificate_%d' % s, LEDGERS / ('prod_certificate_s%s' % ('07' if s == SYSTEMS[1] else '06')) / 'index', standin if s == SYSTEMS[2] else {})
pkg = OUT / 'package'
pkg.mkdir()
(pkg / 'common.json').write_text(json.dumps(common))
man = json.loads((source / 'PACKAGE.json').read_bytes())
frozen = {}
for s in SYSTEMS:
    with np.load(source / ('system_%d.npz' % s)) as z:
        a = {k: z[k] for k in z.files}
    parts = [a['menu_rows'][a['menu_offsets'][i]:a['menu_offsets'][i + 1]] for i in pick]
    b = {k: (v[pick] if v.ndim and v.shape[0] == n else v) for k, v in a.items() if not k.startswith('menu_')}
    b.update(menu_rows=np.concatenate(parts).astype(a['menu_rows'].dtype), menu_offsets=np.concatenate([[0], np.cumsum([len(p) for p in parts])]).astype(a['menu_offsets'].dtype))
    np.savez(pkg / ('system_%d.npz' % s), **b)
    frozen[s] = b
man.update(windows=len(pick), files={f: sha(pkg / f) for f in man['files']}, ledgers={k: v['index_sha256'] for k, v in formal.items()})
package_sha = new(pkg / 'PACKAGE.json', man)
actions = sum(len(w['actions']) for w in rows['formal', SYSTEMS[0]])
swaps_all = sum(x['kind'] == 'R' for w in rows['formal', SYSTEMS[0]] for x in w['actions'])
print('%5.0f FACT %d windows, %d actions, %d replacements per ledger; N6 acts in %s windows, S in %s' % (time.time() - t0, len(pick), actions, swaps_all, [int(frozen[s]['N6_acted'].sum()) for s in SYSTEMS],
                                                                                                      [int(frozen[s]['S_acted'].sum()) for s in SYSTEMS]), flush=True)
h5 = sha(OUT / 'labels.h5')
binding = new(OUT / 'configs/binding.json', dict(approval_sha256=sha(OUT / 'approval.md'), a1_manifest_sha256=package_sha, heldout_h5_sha256=h5, dev_h5_path=str(OUT / 'none.h5'), dev_h5_sha256='0' * 64, dev_cache_windows_sha256='0' * 64, standin_root=str(OUT)))
(OUT / 'configs/release.md').write_text('synthetic release\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n' % (package_sha, h5))
(OUT / 'log').mkdir()
(OUT / 'runs').mkdir()


def variant(name, changes):
    d = OUT / 'code' / name
    shutil.copytree(N6, d)
    text = (d / 'supplement_n6.py').read_text(encoding='utf-8')
    for a, b in changes:
        assert text.count(a) == 1, a
        text = text.replace(a, b)
    (d / 'supplement_n6.py').write_text(text, encoding='utf-8')
    old, now = sha(N6 / 'supplement_n6.py'), sha(d / 'supplement_n6.py')
    (d / 'SHA256SUMS').write_text((N6 / 'SHA256SUMS').read_text().replace(old, now))
    return d


def join(name, code):
    cfg = OUT / 'configs' / (name + '.json')
    digest = new(cfg, dict(mode='rehearsal', code_sha256sums=sha(code / 'SHA256SUMS'), package=str(pkg), package_manifest_sha256=package_sha, delta_lock=dict(path=str(OUT / 'delta.json'), sha256=sha(OUT / 'delta.json')), formal=formal, certificate=certificate,
                           workers=4, standin_binding=str(OUT / 'configs/binding.json'),
                           reader=dict(h5=str(OUT / 'labels.h5'), cache_dir=str(OUT / 'cache'), cache_windows_sha256=sha(OUT / 'cache/WINDOWS.jsonl'), approval_path=str(OUT / 'approval.md'), approval_sha256=sha(OUT / 'approval.md'),
                                       release_path=str(OUT / 'configs/release.md'), release_sha256=sha(OUT / 'configs/release.md'), access_log=str(OUT / 'log' / (name + '.md')), pc_time=world['pc_time'])))
    began, run = time.time(), OUT / 'runs' / name
    rc = subprocess.run([sys.executable, '-I', '-B', str(code / 'join_mtr.py'), str(cfg), digest, str(run)]).returncode
    why = json.loads((run / 'failure.json').read_bytes())['reason'][:200] if (run / 'failure.json').exists() else ''
    events = [json.loads(x) for x in (run / 'events.jsonl').read_text().splitlines()]
    print('%5.0f COST join %s rc %d seconds %.0f; largest process %.2f GiB %s' % (time.time() - t0, name, rc, time.time() - began, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 2**20, why), flush=True)
    return rc, run, events


SCORES = ['scores/%s_%d.npz' % (p, s) for p in ('formal', 'certificate') for s in SYSTEMS] + ['scores/rows.json', 'scores/mask.json', 'SCORES.json', 'RESULTS.json']
rc2, r2, _ = join('r2', R2)
check('S1 the second revision runs on the subset', rc2 == 0)
rc, run, events = join('n6', N6)
check('S1 the trial runs to the end', rc == 0 and (run / 'SUPPLEMENT_N6.json').exists())
if bad:
    print('RESULT FAIL', bad)
    raise SystemExit(1)
check('S2 every registered file is the same bytes with and without the item', all(sha(r2 / f) == sha(run / f) for f in SCORES), '%d files' % len(SCORES))
receipt = json.loads((run / 'SUPPLEMENT_N6.json').read_bytes())
check('S3 the item names its files, the sealed scores and its label', receipt['missing'] == {} and receipt['note'] == '补充分析，非登记终点' and receipt['scores_sha256'] == sha(run / 'SCORES.json') and all(sha(run / f) == v for f, v in receipt['files'].items()) and len(receipt['files']) == 6)
order = [e['step'] for e in events]
check('S4 the item starts after the scores are sealed and before the statistics', order.index('scores_sealed') < order.index('supplement_n6') < order.index('supplements_done') < order.index('results_written'))

# ---- a second computation from the raw shards, and the property of the item
size = lambda d: 1000.0 * fsum(math.hypot(a, b) for a, b in d) / 30
worst, zero_equal, zero_count, step_equal, step_count, best_worst, wrong_seen = 0.0, 0, 0, 0, 0, 0.0, 0
hand = {}
for packing in ('formal', 'certificate'):
    for s in SYSTEMS:
        a, d = frozen[s], OUT / 'ledgers' / ('%s_%d' % (packing, s))
        with np.load(run / ('supplement/n6_start_%s_%d.npz' % (packing, s))) as z:
            item = {k: z[k] for k in z.files}
        with np.load(run / ('scores/%s_%d.npz' % (packing, s))) as z:
            old = {k: z[k] for k in z.files}
        with np.load(run / ('scores/formal_%d.npz' % s)) as z:
            arm = dict(zip(z['arm_names'].tolist(), z['arms']))
        hand[packing, s] = []
        for e, w in enumerate(rows[packing, s]):
            y, kind = label[w['window_id']], [x['kind'] for x in w['actions']]
            swaps = [i for i, k in enumerate(kind) if k == 'R']
            g = item['gain_mm'][item['offsets'][e]:item['offsets'][e + 1]]
            assert len(g) == len(kind) and np.isnan(np.delete(g, swaps)).all()
            mine = []
            if swaps:
                with np.load(d / w['file']) as z:
                    t, p = z['traj'], z['probs']
                V = t[np.arange(len(p)), p.argmax(1)][:, :30].astype(np.float64)
                start = a['C_med'][e] - (a['N6_step'][e] if a['N6_acted'][e] else 0.0)
                base = size(start - y)
                mine = [base - size(start + (V[i] - a['S0'][e]) - y) for i in swaps]
                worst = max(worst, float(np.abs(np.array(mine) - g[swaps]).max()))
                calibrated = arm['C-med'][e] - old['scalars'][4, old['offsets'][e]:old['offsets'][e + 1]][swaps]
                same = calibrated.tobytes() == g[swaps].tobytes()
                if a['N6_acted'][e]:
                    step_count, step_equal = step_count + 1, step_equal + same
                else:
                    zero_count, zero_equal = zero_count + 1, zero_equal + same
                    first = base - size(start + (V[swaps[0]] - a['C_med'][e]) - y)
                    wrong_seen += abs(first - g[swaps[0]]) > 1e-6
            b = max([0.0] + mine)
            c = mine[swaps.index(int(a['S_best'][e]))] if a['S_acted'][e] else 0.0
            best_worst = max(best_worst, abs(b - item['best_mm'][e]), abs(c - item['chosen_mm'][e]))
            hand[packing, s].append((b, c))
check('S5 every gain equals the second computation', worst < 1e-8, '%d gains, largest difference %.2g mm' % (6 * swaps_all, worst))
check('S6 without an N6 step the group is the calibrated-start group, bit for bit', zero_equal == zero_count > 0, '%d of %d windows' % (zero_equal, zero_count))
check('S6 with an N6 step no window is', step_equal == 0 < step_count, '%d windows' % step_count)
check('S6 must fail: displacement from the calibrated output', wrong_seen == zero_count, 'seen in %d of %d windows' % (wrong_seen, zero_count))
check('S7 best and chosen per window equal the second computation', best_worst < 1e-8, 'largest difference %.2g mm' % best_worst)
# day-equal means by hand: window, recording, vehicle-day
worst = 0.0
for packing in ('formal', 'certificate'):
    for k, name in enumerate(('best', 'chosen')):
        points = []
        for s in SYSTEMS:
            tree = {}
            for w, v in zip(common['windows'], hand[packing, s]):
                tree.setdefault((w['city'], w['vehicle_day']), {}).setdefault(w['recording'], []).append(v[k])
            points.append(np.mean([np.mean([np.mean(x) for x in r.values()]) for r in tree.values()]))
            worst = max(worst, abs(points[-1] - receipt['tables'][packing][name][str(s)]['point']))
        worst = max(worst, abs(np.mean(points) - receipt['tables'][packing][name]['average']['point']))
check('S8 the day-equal means equal a second computation', worst < 1e-8, '%d vehicle-days, largest difference %.2g mm; day band usable %s' % (len(tree), worst, receipt['tables']['formal']['best']['average']['day']['usable']))

# ---- faults: the item is lost and recorded, everything registered stays the same bytes
fault = "    gains = window_gains(store.get(e), swaps"
for name, changes, lost in (('fault', [(fault, "    if e == 50 and packing == 'certificate':\n        raise RuntimeError('made up')\n" + fault)], {'certificate': 'RuntimeError'}),
                            ('dead_worker', [(fault, "    if e == 50:\n        import os; os._exit(9)\n" + fault), ('WAIT_SECONDS = 7200', 'WAIT_SECONDS = 20')], {'formal': 'TimeoutError', 'certificate': 'TimeoutError'})):
    rc, r, ev = join(name, variant(name, changes))
    got = json.loads((r / 'SUPPLEMENT_N6.json').read_bytes())
    check('S9 %s: recorded as missing, the join ends, registered files unchanged' % name, rc == 0 and got['missing'] == lost and all(sha(r2 / f) == sha(r / f) for f in SCORES), str(got['missing']))

seen = {e['step'] + str(e.get('packing', '')) + str(e.get('system', '')): e['t'] for e in events}
steps = [seen['scores_sealed']] + [seen['supplement_n6' + p + str(s)] for p in ('formal', 'certificate') for s in SYSTEMS]
print('%5.0f FACT item seconds, 4 workers: %s; from sealed scores to the end %.1f' % (time.time() - t0, ' '.join('%.1f' % (b - a) for a, b in zip(steps, steps[1:])), seen['supplements_done'] - seen['scores_sealed']))
print('%5.0f FACT files %d bytes for %d actions in six ledgers' % (time.time() - t0, sum(os.path.getsize(run / f) for f in receipt['files']), 6 * actions))
print('RESULT', 'PASS' if not bad else 'FAIL %s' % bad)
