"""CL1148: who is in the table, and the arrays that do not depend on a model.
Usage: python -B ego_arrays.py count  <out.json> [root ...]          counts and v0 distribution only, all 100 roots by default; no arrays, no forwards
       python -B ego_arrays.py arrays <root> [limit]                 <OUT>/common/<root>.npz (read-only) and its receipt
       python -B ego_arrays.py arrays-all                            the same for all 100 roots, finished ones skipped
A record is an ego record when its center_objects_id is the scene's sdc_id. It enters the table when raw frames 19 and 20 and the first 30 future frames are valid and v0 >= 0.5 m/s.
The future frames read here are training data. Prints counts, v0 counts per 1 m/s, PASS/FAIL and digests."""
import io, json, math, sqlite3, sys, time, zlib
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import torch

import ctrain_lib as L


def member_lists(roots, name='membership.jsonl'):
    """{root: {scene: set of centers}} from one cohort file whose digest is the registered one; also its row count."""
    p = L.data_path(L.COHORT / name)
    if L.sha(p) != L.COHORT_SHA[name]:
        L.stop(6, f'{name} digest differs')
    out, n, wanted = {r: defaultdict(list) for r in roots}, 0, set(roots)
    with p.open(encoding='utf-8') as f:
        for line in f:
            r = json.loads(line); n += 1
            if r['root_id'] in wanted:
                out[r['root_id']][r['scenario_id']].append(int(r['center_objects_id']))
    return out, n


def db(path):
    return sqlite3.connect(L.data_path(path).as_uri() + '?mode=ro&immutable=1', uri=True)


def scenes(root):
    """(scene id, record) of one root, in id order."""
    con = db(L.STORE / f'{root}.sqlite')
    for sid, payload in con.execute('SELECT id, payload FROM scenes ORDER BY id'):
        yield sid, torch.load(io.BytesIO(zlib.decompress(payload)), weights_only=True, map_location='cpu')
    con.close()


def check_population(pairs, sdc_of):
    """The list in hand must be the ego list: every center is its scene's SDC, at most one per scene, and no SDC that is a member is missing."""
    per_scene = Counter(s for s, _ in pairs)
    return dict(not_sdc=sum(c != sdc_of[s] for s, c in pairs), repeated_scenes=sum(v > 1 for v in per_scene.values()), records=len(pairs))


def ego(record):
    """Model-independent quantities of the SDC row, from the NDPNet store (float32 copies of the Scenario fields)."""
    a = record['agent']; k = a['id'].tolist().index(record['sdc_id'])
    pos, vel, head = a['position'][k, :, :2].numpy(), a['velocity'][k, :, :2].numpy(), a['heading'][k].numpy()
    raw = a['length'][k].numpy() > 0                                            # history validity: an invalid state carries no size
    both = a['valid_mask'][k, :21].numpy()                                      # t and t-1 valid
    if not np.array_equal(both[1:], raw[1:] & raw[:-1]):
        L.stop(8, 'history validity does not agree with the stored mask')
    return dict(pos=pos, vel=vel[:21], head=head[:21], raw=raw, future=a['predict_mask'][k, 21:81].numpy(), v0=math.hypot(float(vel[20, 0]), float(vel[20, 1])))


def selected(e):
    return bool(e['raw'][19] and e['raw'][20] and e['future'][:30].all())


def point_limit(e):
    """Largest difference the two copies of a future point may have: 2 mm, or the rounding of the store's float32 world coordinates where that is larger (half a spacing of x plus half a spacing of y, after a rotation)."""
    s = np.spacing(np.abs(e['pos'][20:51]).max(0).astype(np.float32)); return max(2e-3, 0.5 * float(s[0] + s[1]) + 1e-5)


def count(out, roots):
    t0 = time.time(); lists, rows = member_lists(roots); orders = {s: member_lists(roots, f'order_{s}.jsonl') for s in L.SEEDS}
    doc = dict(member_rows=rows, roots={}, v0_all=np.zeros(31, int), v0_used=np.zeros(31, int), v0_edge=0, v0_max=0.0, coord_max=0.0, coord_log2=[0] * 20)
    if rows != L.MEMBERS or any(n != rows for _, n in orders.values()):
        L.stop(6, 'row count of the cohort files differs')
    for root in roots:
        e_list, n_scene, sel, used, v_all, v_used = [], 0, 0, 0, [], []; sdc_of = {}
        for sid, rec in scenes(root):
            n_scene += 1; sdc_of[sid] = rec['sdc_id']
            if rec['sdc_id'] not in lists[root][sid]:
                continue
            e = ego(rec); e_list.append((sid, rec['sdc_id'])); v_all.append(e['v0']); doc['coord_max'] = max(doc['coord_max'], float(np.abs(e['pos'][20]).max()))
            if selected(e):
                sel += 1
                if e['v0'] >= 0.5:
                    used += 1; v_used.append(e['v0']); doc['coord_log2'][max(0, int(math.floor(math.log2(max(1.0, float(np.abs(e['pos'][20:51]).max()))))))] += 1; doc['v0_edge'] += e['v0'] == 0.5
        p = check_population(e_list, sdc_of)
        same = [sum(sdc_of[s] in c for s, c in o[0][root].items()) for o in orders.values()]
        con = db(L.PACKS / f'{root}.sqlite'); keys = Counter(con.execute('SELECT scene, center FROM members').fetchall()); con.close()
        packs = sum(sdc_of.get(s) == c for s, c in keys)
        centers = sum(map(len, lists[root].values()))
        if p['not_sdc'] or p['repeated_scenes'] or set(same) != {p['records']} or packs != p['records'] or sum(keys.values()) != centers or set(sdc_of) != set(lists[root]):
            L.stop(8, f'{root}: the ego record lists disagree')
        doc['roots'][root] = dict(scenes=n_scene, centers=centers, ego=p['records'], selected=sel, used=used)
        doc['v0_all'] += L.histogram(v_all) if v_all else 0; doc['v0_used'] += L.histogram(v_used) if v_used else 0; doc['v0_max'] = max([doc['v0_max'], *v_all])
    tot = {k: sum(r[k] for r in doc['roots'].values()) for k in ('scenes', 'centers', 'ego', 'selected', 'used')}
    doc.update(total=tot, v0_all=doc['v0_all'].tolist(), v0_used=doc['v0_used'].tolist(), seconds=time.time() - t0)
    L.save_json(out, doc)
    print('COUNT roots', len(roots), ' '.join(f'{k} {v}' for k, v in tot.items())); print('COUNT_LISTS_AGREE membership, three orders, pack keys PASS')
    print('V0_ALL', *doc['v0_all']); print('V0_USED', *doc['v0_used']); print('V0_EQUAL_TO_EDGE', doc['v0_edge']); print('V0_MAX_FLOOR', int(doc['v0_max'])); print('COORD_MAX_FLOOR', int(doc['coord_max'])); print('COORD_LOG2_USED', *doc['coord_log2'])
    print('SECONDS', round(doc['seconds']), flush=True)


def all_roots():
    r = sorted(p.stem for p in L.STORE.glob('training-*.sqlite'))
    if len(r) != 100:
        L.stop(8, f'{len(r)} roots instead of 100')
    return r


def arrays(root, limit=None, out=None, shift=0, swap=False, lists=None):
    """limit: first records only (trial). shift and swap break the truth on purpose, for the failure cases."""
    import dense_input as D
    out = Path(out or L.OUT / 'common'); out.mkdir(parents=True, exist_ok=True); dest = out / f'{root}.npz'
    if L.finished(dest):
        print('ALREADY', root); return dest
    L.free_gate(L.ROOT_FREE)
    lists = lists or member_lists([root])[0]; rows, bad = [], Counter(); sdc_of = {}
    con = db(L.PACKS / f'{root}.sqlite')
    for sid, rec in scenes(root):
        sdc = sdc_of[sid] = rec['sdc_id']
        if sdc not in lists[root][sid] or (limit and len(rows) >= limit):
            continue
        e = ego(rec); item = D.read_item(con, sid, sdc); n = item['normalizer']
        pose = (float(n.x), float(n.y), float(e['head'][20]))
        y = L.to_heading(e['pos'][21 + shift:51 + shift], pose); y = y[:, ::-1] if swap else y
        # the same future points from the DenseTNT pack: normalized frame, forward = +y there, so (forward, left) = (y, -x)
        label = np.asarray(item['labels'][:30], np.float64); other = np.stack([label[:, 1], -label[:, 0]], -1); ok = e['future'][:30]
        bad['pose'] += not (n.yaw == math.pi / 2 - pose[2] and np.array_equal(np.asarray(pose[:2], np.float32), e['pos'][20]))
        bad['speed'] += abs(item['speed'] - e['v0']) > 1e-9
        bad['future_validity'] += not np.array_equal(np.asarray(item['labels_is_valid'], bool), e['future'])
        bad['future_points'] += not (np.abs(y - other)[ok] < point_limit(e)).all()
        bad['actors'] += list(item['actor_ids']) != list(rec['ranks'][sdc][:32])
        bad['agent_input'] += not D.agents_equal(item, rec, sdc)
        rows.append(dict(scene=sid, sdc=sdc, pose=pose, v0=e['v0'], y=np.where(ok[:, None], y, np.nan), future_valid=e['future'], selected=selected(e),
                         hist_xy=e['pos'][:21], hist_velocity=e['vel'], hist_heading=e['head'], hist_valid=e['raw']))
    con.close(); p = check_population([(r['scene'], r['sdc']) for r in rows], sdc_of); expected = sum(sdc_of[s] in c for s, c in lists[root].items())
    bad['population'] += bool(p['not_sdc'] or p['repeated_scenes'] or (limit is None and p['records'] != expected))
    for k in ('population', 'pose', 'speed', 'future_validity', 'future_points', 'actors', 'agent_input'):
        print('CHECK', k, 'PASS' if not bad[k] else f'FAIL {bad[k]}')
    if any(bad.values()):
        L.stop(8, f'{root}: checks failed, nothing written')
    types = dict(scene=None, sdc=np.int64, pose=np.float64, v0=np.float64, y=np.float64, future_valid=bool, selected=bool, hist_xy=np.float32, hist_velocity=np.float32, hist_heading=np.float32, hist_valid=bool)
    d = L.save_npz(dest, **{k: np.asarray([r[k] for r in rows], t) for k, t in types.items()}); L.save_json(L.receipt(dest), dict(root=root, records=len(rows), selected=sum(r['selected'] for r in rows), limit=limit, sha256=d))
    print('COMMON', root, 'records', len(rows), 'selected', sum(r['selected'] for r in rows), 'sha256', d, flush=True)
    return dest


if __name__ == '__main__':
    if sys.argv[1] == 'count':
        count(Path(sys.argv[2]), sys.argv[3:] or all_roots())
    elif sys.argv[1] == 'arrays-all':
        roots = all_roots(); every, _ = member_lists(roots)
        for r in roots:
            L.yield_point(); arrays(r, lists=every)
        print('FORWARD_READY roots', len(roots), flush=True)
    else:
        arrays(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
