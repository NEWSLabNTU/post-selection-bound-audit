"""A1 and A2 on the real development inputs (history only, no label): the apply step's own features against the accepted 31-slot table, bit by
bit, and the identity index built from MTR inputs against the accepted history-cache index.
usage: python -B check_dev.py APPLY_CODE SCORING_CODE INPUT_DIR WINDOWS_SHA FEATURE_DIR FEATURE_MANIFEST_SHA CACHE_DIR CACHE_SHA LEDGER_DIR OUT"""
import copy
import csv
import json
import shutil
import sys
import time
from pathlib import Path

APPLY, SCORING, INPUTS, WSHA, FEAT, FSHA, CACHE, CSHA, LEDGER, OUT = (sys.argv[1:11])
sys.path[:0] = [APPLY]
import numpy as np  # noqa: E402
import make_identity_index  # noqa: E402
import load_heldout as LH  # noqa: E402
import mtr_windows as MW  # noqa: E402
from cl162 import core as PC, features_v1 as FV  # noqa: E402
from wfledger import history as HC, storage as ST  # noqa: E402

sys.path.append(SCORING)
out = Path(OUT)
out.mkdir()
(out / 'scratch').mkdir()
failed = []


def check(name, ok, detail=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail), flush=True)
    if not ok:
        failed.append(name)


t0 = time.time()
feat = Path(FEAT)
manifest = ST.json_verified(feat / 'MANIFEST.json', FSHA)
tables = {}
for name in ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy', 'hcv_m_i.npy', 'x_o.npy', 'x_oi.npy'):
    if ST.file_sha(feat / name) != manifest[name]['sha256']:
        raise SystemExit('feature table ' + name)
    tables[name] = list(csv.DictReader((feat / name).open(encoding='utf-8', newline=''))) if name.endswith('.csv') else np.load(feat / name, mmap_mode='r')
ev = tables['eval_windows.csv']
metas = MW.load_inputs(FV, ST, INPUTS, WSHA)
print('INPUTS', len(metas), 'seconds %.0f' % (time.time() - t0), flush=True)
text = 'window_id,recording_id,vehicle_day,city\n' + ''.join('%s,%s,%s,%s\n' % (MW.label_key(metas[r['window_id']]['window_key']), r['recording_id'], r['vehicle_day'], r['city_stratum']) for r in ev)
(out / 'attributes.csv').write_bytes(text.encode('utf-8'))
attributes = LH.read_attributes(text.encode('utf-8'))
win = MW.Windows(PC, FV, ST, metas, attributes, 8, out / 'scratch')
print('FEATURES rows', win.n_oi, 'seconds %.0f' % (time.time() - t0), flush=True)
check('A1 windows, order, sizes', [r['window_id'] for r in ev] == win.window_id and [int(r['N_w']) for r in ev] == win.N.tolist() and [int(r['L_w']) for r in ev] == win.L.tolist()
      and [int(r['widx']) for r in ev] == win.widx.tolist(), '%d windows, %d replaceable' % (win.n, win.n_repl))
check('A1 anchor speed', [repr(float(x)) for x in win.v0] == [r['ego_speed_t0_mps'] for r in ev])
same = lambda a, b: a.shape == b.shape and a.dtype == b.dtype and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()
check('A1 x_o bit for bit', same(win.x_o, tables['x_o.npy']), str(win.x_o.shape))
chunks = all(same(win.x_oi[a:a + 100000], tables['x_oi.npy'][a:a + 100000]) for a in range(0, win.n_oi, 100000))
check('A1 x_oi bit for bit', win.x_oi.shape == tables['x_oi.npy'].shape and chunks, str(win.x_oi.shape))
check('A1 row index', np.array_equal(np.column_stack([win.row_window, win.row_o, win.row_i, win.row_r]), tables['index_oi.npy']))
check('A1 H_cv geometry bit for bit', same(win.m_o, tables['hcv_m_o.npy']) and same(win.m_i, tables['hcv_m_i.npy']))
wi = tables['windows_index.csv']
check('A1 offsets', [int(r['row_offset']) for r in wi] == win.row_off.tolist() and [int(r['cand_offset']) for r in wi] == win.cand_off.tolist())
w = win.window_id[int(win.repl_eval[7])]                                                # selftest: one coordinate, one ulp
arrays = ST.npz_read(metas[w]['history'], metas[w]['history_sha256'])
at = int(np.flatnonzero(arrays['cand_obj_trajs_mask'][0])[-1])
arrays['cand_obj_trajs'][0, at, 0] = np.nextafter(arrays['cand_obj_trajs'][0, at, 0], np.float32(1e9))
ST.npz_new(out / 'ulp.npz', arrays)
_, changed = MW.window_table(FV, ST, dict(metas[w], history=str(out / 'ulp.npz'), history_sha256=ST.file_sha(out / 'ulp.npz')))
a0 = int(win.row_off[7])
check('SELFTEST one ulp in one coordinate is seen', not same(changed['x_oi'], np.array(tables['x_oi.npy'][a0:a0 + int(win.n_rows[7])])))

sha, n = make_identity_index.build(INPUTS, WSHA, str(out / 'attributes.csv'), ST.file_sha(out / 'attributes.csv'), str(out / 'identity'))
mine = {r['window_id']: r for r in HC.load_cache_index(out / 'identity', sha)['windows']}
theirs = {r['window_id']: r for r in HC.load_cache_index(CACHE, CSHA)['windows']}
FIELDS = ('key', 'vehicle_day', 'slot_ids', 'candidate_ids')
differs = lambda a, b: [x for x in set(a) | set(b) if x not in a or x not in b or any(a[x][f] != b[x][f] for f in FIELDS)]
check('A2 identity index equals the accepted cache index', not differs(mine, theirs), '%d windows' % n)
bad = copy.deepcopy(mine)
bad[w]['candidate_ids'][:2] = bad[w]['candidate_ids'][:2][::-1]
check('SELFTEST two swapped candidates are seen', differs(bad, theirs) == ([w] if len(mine[w]['candidate_ids']) > 1 else []) and len(mine[w]['candidate_ids']) > 1)

import index_mtr_ledger as IX  # noqa: E402

got = {}
for name, cache, csha in (('accepted', CACHE, CSHA), ('identity', str(out / 'identity'), sha)):
    d = out / ('ledger_' + name)
    shutil.copytree(LEDGER, d, ignore=shutil.ignore_patterns('index'))
    head = json.loads((d / 'HEADER.json').read_bytes())
    _, isha, windows, actions = IX.build(d, head['ledger_jsonl_sha256'], 'formal', cache, csha)
    got[name] = (json.loads((d / 'index/INDEX.json').read_bytes())['windows'], json.loads((d / 'index/HEADER.json').read_bytes()), windows, actions)
a, b = got['accepted'], got['identity']
check('A2 the ledger index is the same from either source', a[0] == b[0] and {k for k in a[1] if a[1][k] != b[1][k]} == {'cache_sha256'}, '%d windows %d actions' % a[2:])
print('seconds %.0f' % (time.time() - t0))
print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
raise SystemExit(bool(failed))
