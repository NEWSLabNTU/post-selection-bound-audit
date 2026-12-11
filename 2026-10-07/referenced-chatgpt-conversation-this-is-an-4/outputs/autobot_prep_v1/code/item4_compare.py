"""Item 4(5)(6)(7) + item 3(2)(5). CPU. Phase `table`: fix the field classification table (from the PRODUCTION export + explicit overrides) and its
SHA256. Phase `compare`: refuses to run unless the table hash is unchanged; compares by sample key / target id."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
import csv, fnmatch, hashlib, json, pickle, re, time
from pathlib import Path
import numpy as np
P = Path('/root/autodl-tmp/autobot_prep_v1'); I = P / 'item4'; PE = I / 'prod_export'; RG = I / 'regen'
S = json.loads((I / 'crossmachine_samples.json').read_text())['samples']
# explicit overrides (pattern -> class). c = must be identical; f = machine-determined, recorded only; e-members are checked for NaN/Inf.
OVERRIDE = [('sn:tracks/*/state/valid', 'c', 'validity mask'), ('sn:metadata/ts', 'c', 'time'), ('sn:metadata/sample_rate', 'c', 'time step'), ('cache:center_gt_final_valid_idx', 'c', 'integer index stored as float'),
            ('cache:center_gt_trajs_mask', 'c', 'mask'), ('cache:obj_trajs_future_mask', 'c', 'mask'), ('cache:obj_trajs_mask', 'c', 'mask'), ('cache:map_polylines_mask', 'c', 'mask'),
            ('cachemeta:h5_path', 'f', 'absolute path of the h5 file'), ('cachemeta:group_name', 'f', 'h5 group name <dataset>-<worker>-<count>-<i>: the count is the position inside the unit that was converted'),
            ('cachemeta:file_list_entry/h5_path', 'f', 'absolute path of the h5 file')]
E_FIELDS = {'obj_trajs': (..., slice(0, 2)), 'obj_trajs_mask': None, 'track_index_to_predict': None, 'map_polylines': (..., slice(0, 2)), 'map_polylines_mask': None, 'center_gt_trajs': (..., slice(0, 2)), 'center_gt_trajs_mask': None, 'center_gt_final_valid_idx': None}
IDSEG = [(r'^(sn:tracks)/[^/]+', r'\1/*'), (r'^(sn:map_features)/[^/]+', r'\1/*'), (r'^(sn:dynamic_map_states)/[^/]+', r'\1/*'), (r'^(sn:metadata/object_summary)/[^/]+', r'\1/*'), (r'^(sn:metadata/number_summary/[^/]+)/[^/]+$', r'\1/*')]
def pat(path):
    for a, b in IDSEG: path = re.sub(a, b, path)
    return re.sub(r'\[\d+\]', '[]', path)
def leaves(o, path):
    if isinstance(o, dict):
        if not o: yield path + '/{}', o
        for k in o: yield from leaves(o[k], f'{path}/{k}' if not path.endswith(':') else f'{path}{k}')
    elif isinstance(o, (list, tuple)) and any(isinstance(x, (dict, list, tuple, np.ndarray)) for x in o):
        for i, x in enumerate(o): yield from leaves(x, f'{path}[{i}]')
    else: yield path, o
def kind(v):
    if isinstance(v, np.ndarray): return f'ndarray:{v.dtype}'
    if isinstance(v, (np.floating,)): return f'npscalar:{v.dtype}'
    if isinstance(v, (np.integer, np.bool_)): return f'npscalar:{v.dtype}'
    return type(v).__name__
def auto_class(k):
    if k in ('ndarray:float32', 'npscalar:float32'): return 'a'
    if k in ('ndarray:float64', 'npscalar:float64', 'float'): return 'b'
    if k.startswith(('ndarray:float', 'npscalar:float', 'ndarray:complex')): return 'g'
    if k.startswith(('ndarray:int', 'ndarray:uint', 'ndarray:bool', 'ndarray:<U', 'ndarray:|S', 'ndarray:object', 'npscalar:int', 'npscalar:uint', 'npscalar:bool')) or k in ('str', 'int', 'bool', 'NoneType', 'list', 'tuple', 'dict', 'bytes', 'set', 'frozenset'): return 'c'
    return 'g'
def classify(p, k):
    for q, c, _ in OVERRIDE:
        if fnmatch.fnmatchcase(p, q): return c
    return auto_class(k)
def load_prod(s):
    sn = pickle.loads((PE / 'sn' / s['role'] / s['unit'] / s['export_file']).read_bytes()); c = pickle.loads((PE / 'cache' / f"{s['role']}__{s['unit']}__{s['sn_id']}.pkl").read_bytes()); return sn, c['record'], c['meta']
def load_regen(s):
    import h5py
    sn = pickle.loads((RG / 'sn' / s['role'] / s['unit'] / s['export_file']).read_bytes()); idx = RG / 'cache' / s['unit'] / s['role'] / 'file_list.pkl'; fl = pickle.loads(idx.read_bytes())
    for k, v in fl.items():
        with h5py.File(v['h5_path'], 'r') as f:
            g = f[k]
            if g['scenario_id'][()].decode() == s['sn_id']:
                rec = {n: (g[n][()].decode('utf-8') if g[n].dtype.type == np.bytes_ else g[n][()]) for n in g.keys()}
                return sn, rec, dict(group_name=k, h5_path=v['h5_path'], file_list_entry={kk: (vv if isinstance(vv, str) else np.asarray(vv)) for kk, vv in v.items()}, h5_dtypes={n: str(g[n].dtype) for n in g.keys()})
    raise KeyError(s['sn_id'])

def phase_table():
    rows = {}
    for s in S:
        sn, rec, meta = load_prod(s)
        for root, obj in [('sn:', sn), ('cache:', rec), ('cachemeta:', meta)]:
            for path, v in leaves(obj, root):
                p = pat(path); k = kind(v); r = rows.setdefault((p, k), dict(pattern=p, python_or_dtype=k, example_shape=str(getattr(v, 'shape', '')), occurrences=0)); r['occurrences'] += 1
    out = []
    for (p, k), r in sorted(rows.items()):
        c = classify(p, k); r.update(category=c, basis=next((why for q, cc, why in OVERRIDE if fnmatch.fnmatchcase(p, q)), 'by dtype'), nan_inf_forbidden=(p.startswith('cache:') and p[6:] in E_FIELDS)); out.append(r)
    with (I / 'field_classification.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    sha = hashlib.sha256((I / 'field_classification.csv').read_bytes()).hexdigest(); (I / 'field_classification.sha256').write_text(sha + '\n')
    from collections import Counter
    print('patterns', len(out), dict(Counter(r['category'] for r in out)), 'sha256', sha); [print(' ', r['pattern'], r['python_or_dtype']) for r in out if r['category'] in ('g', 'f')]

def cmp_leaf(a, b, cat):
    """returns (status, max_abs, max_ulp); status in identical / equivalent / FAIL:<why>"""
    if cat == 'c' or not (isinstance(a, (np.ndarray, np.floating, float)) and isinstance(b, (np.ndarray, np.floating, float))):
        if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
            ok = isinstance(a, np.ndarray) and isinstance(b, np.ndarray) and a.dtype == b.dtype and a.shape == b.shape and (a.tobytes() == b.tobytes() if a.dtype != object else a.tolist() == b.tolist())
        else: ok = type(a) == type(b) and a == b
        return ('identical' if ok else 'FAIL:not identical (category c)'), 0.0, 0.0
    x, y = np.asarray(a), np.asarray(b)
    if x.dtype != y.dtype or x.shape != y.shape: return 'FAIL:dtype/shape', None, None
    if not (np.array_equal(np.isnan(x), np.isnan(y)) and np.array_equal(np.isposinf(x), np.isposinf(y)) and np.array_equal(np.isneginf(x), np.isneginf(y))): return 'FAIL:NaN/Inf pattern (category d)', None, None
    if x.tobytes() == y.tobytes(): return 'identical', 0.0, 0.0
    fin = np.isfinite(x); xa, ya = x[fin], y[fin]; d = np.abs(xa.astype(np.float64) - ya.astype(np.float64)) if x.dtype == np.float64 else np.abs(xa - ya)
    ulp = np.spacing(np.maximum(np.abs(xa), np.abs(ya)).astype(x.dtype)); floor = 1e-6 if cat == 'a' else 1e-9; tol = np.maximum(4 * ulp.astype(np.float64), floor)
    ok = bool((d.astype(np.float64) <= tol).all()); return ('equivalent' if ok else 'FAIL:beyond tolerance'), float(d.max()), float((d.astype(np.float64) / ulp.astype(np.float64)).max())

def phase_compare():
    assert hashlib.sha256((I / 'field_classification.csv').read_bytes()).hexdigest() == (I / 'field_classification.sha256').read_text().strip(), 'classification table changed after it was fixed'
    table = {(r['pattern'], r['python_or_dtype']): r for r in csv.DictReader((I / 'field_classification.csv').open(encoding='utf-8'))}
    sys.argv = [sys.argv[0], 'none']; sys.path.insert(0, str(P / 'item1/adapter')); import cert_autobot as ca                      # fixed adapter code
    ca.stub_package('unitraj.models', ca.REPOS / 'UniTraj/unitraj/models'); ca.stub_package('unitraj.datasets', ca.REPOS / 'UniTraj/unitraj/datasets')
    cfg, _ = ca.build_cfg(); ca.OUT = I / 'adapter_out'; ca.OUT.mkdir(exist_ok=True); Mem, Cus = ca.make_dataset_classes(); cus = Cus(cfg); mem = Mem(cfg)
    detail = []; sample_res = []; abnormal = []; item3 = []
    for s in S:
        ps, pr, pm = load_prod(s); rs, rr, rm = load_regen(s); st = dict(key=s['key'], role=s['role'], city=s['city'], sn_id=s['sn_id'], target=str(pr['center_objects_id']))
        for root, a, b in [('sn:', ps, rs), ('cache:', pr, rr), ('cachemeta:', pm, rm)]:
            la = dict(leaves(a, root)); lb = dict(leaves(b, root))
            st['key_sets_equal_' + root[:-1]] = set(la) == set(lb); st['key_order_equal_' + root[:-1]] = list(la) == list(lb); common = [k for k in la if k in lb]
            if set(la) != set(lb): detail.append(dict(sample=s['key'], pattern=root, path=root, category='c', status='FAIL:key set differs', max_abs='', max_ulp='', prod_value=str([k for k in la if k not in lb][:5]), regen_value=str([k for k in lb if k not in la][:5])))
            elif list(la) != list(lb): detail.append(dict(sample=s['key'], pattern=root, path=root, category='order', status='ORDER:same key set, different key order', max_abs='', max_ulp='', prod_value='', regen_value=''))
            for path in common:
                p = pat(path); k = kind(la[path]); row = table.get((p, k))
                if row is None: detail.append(dict(sample=s['key'], pattern=p, path=path, category='g', status='FAIL:field not in the fixed table', max_abs='', max_ulp='', prod_value='', regen_value='')); continue
                cat = row['category']
                if cat == 'g': detail.append(dict(sample=s['key'], pattern=p, path=path, category='g', status='FAIL:unclassifiable float type', max_abs='', max_ulp='', prod_value='', regen_value='')); continue
                if cat == 'f': detail.append(dict(sample=s['key'], pattern=p, path=path, category='f', status='recorded only', max_abs='', max_ulp='', prod_value=str(la[path])[:160], regen_value=str(lb[path])[:160])); continue
                status, ma, mu = cmp_leaf(la[path], lb[path], cat); detail.append(dict(sample=s['key'], pattern=p, path=path, category=cat, status=status, max_abs=ma, max_ulp=mu, prod_value='', regen_value=''))
        for side, rec in [('production', pr), ('regenerated', rr)]:
            for f, sl in E_FIELDS.items():
                v = np.asarray(rec[f]); v = v[sl] if sl is not None else v
                if v.dtype.kind == 'f' and not np.isfinite(v).all(): abnormal.append(dict(sample=s['key'], side=side, field=f))
        # native Top-14 identities and slot order on the in-memory path, with the fixed adapter, both sides
        slots = []
        for sd in (ps, rs): cus.custom = None; cus.run(sd); slots.append([str(x) for x in cus.slot_ids])
        st.update(top14_slots_production=slots[0], top14_identical=slots[0] == slots[1], slots=len(slots[0])); sample_res.append(st)
        # ---- item 3(2): prediction-target field actually present? (object ids / types only)
        md = rs['metadata']; item3.append(dict(key=s['key'], role=s['role'], tracks_to_predict_in_metadata=('tracks_to_predict' in md), tracks_to_predict_value=str(md.get('tracks_to_predict'))[:60], object_summary_present=('object_summary' in md), objects=len(md.get('object_summary', {})),
                          object_types=dict(__import__('collections').Counter(v['type'] for v in md.get('object_summary', {}).values()))))
    with (I / 'comparison_detail.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(detail[0])); w.writeheader(); w.writerows(detail)
    per = {}
    for d in detail:
        if d['category'] in ('a', 'b', 'c'):
            r = per.setdefault((d['pattern'], d['category']), dict(pattern=d['pattern'], category=d['category'], leaves=0, identical=0, equivalent=0, failed=0, max_abs=0.0, max_ulp=0.0)); r['leaves'] += 1
            r['identical'] += d['status'] == 'identical'; r['equivalent'] += d['status'] == 'equivalent'; r['failed'] += d['status'].startswith('FAIL')
            if d['status'] == 'equivalent': r['max_abs'] = max(r['max_abs'], d['max_abs']); r['max_ulp'] = max(r['max_ulp'], d['max_ulp'])
    with (I / 'comparison_by_field.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(next(iter(per.values())))); w.writeheader(); w.writerows(per.values())
    fails = [d for d in detail if d['status'].startswith('FAIL')]; nonid = [r for r in per.values() if r['equivalent']]
    verdict = '未通过' if (fails or abnormal or not all(x['top14_identical'] for x in sample_res)) else ('逐位相同' if not nonid else '数值等价')
    order_only = [d['sample'] + ' ' + d['path'] for d in detail if d['status'].startswith('ORDER')]
    res = dict(samples=sample_res, compared_leaves=sum(d['category'] in 'abc' for d in detail), identical=sum(d['status'] == 'identical' for d in detail), equivalent=sum(d['status'] == 'equivalent' for d in detail), failed=len(fails), first_failure=(fails[0] if fails else None),
               nan_inf_in_model_or_gt_tensors=abnormal, fields_equivalent_not_identical=nonid, machine_fields_recorded=sum(d['category'] == 'f' for d in detail), verdict_on_verified_samples=verdict, key_order_differs_with_same_key_set=order_only, harness_version='v2 (see patch_item4_compare_v2.py)', table_sha256=(I / 'field_classification.sha256').read_text().strip())
    (I / 'comparison_summary.json').write_text(json.dumps(res, indent=1, ensure_ascii=False)); (P / 'item3/item3_2_metadata_fields.json').write_text(json.dumps(item3, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != 'samples'}, ensure_ascii=False)[:1500]); print([(x['key'][-18:], x['top14_identical'], x['slots']) for x in sample_res]); print(json.dumps(item3)[:900])
    # ---- item 3(5): revised configuration on the TRAIN samples (what the current code actually does)
    from omegaconf import OmegaConf
    cfg2 = OmegaConf.create(OmegaConf.to_container(cfg)); cfg2.only_train_on_ego = False; cfg2.object_type = ['VEHICLE']; mem2 = Mem(cfg2); out = []
    for s in [x for x in S if x['role'] == 'train']:
        sd = pickle.loads((RG / 'sn' / s['role'] / s['unit'] / s['export_file']).read_bytes()); t0 = time.time(); recs = mem2.run(sd); dt = time.time() - t0; t0 = time.time(); ego = mem.run(sd); dt_ego = time.time() - t0
        os_ = sd['metadata']['object_summary']; veh = [k for k, v in os_.items() if v['type'] == 'VEHICLE']
        ids = [] if recs is None else [str(r['center_objects_id']) for r in recs]; nb = [] if recs is None else [int(sum(np.asarray(v).nbytes for v in r.values() if isinstance(v, np.ndarray))) for r in recs]
        out.append(dict(key=s['key'], targets=len(ids), ego_is_target=('ego' in ids), vehicles_in_object_summary=len(veh), vehicles_valid_ratio_ge_half=sum(os_[k]['valid_length'] / os_[k]['track_length'] >= .5 for k in veh),
                        vehicles_moving_ge_2m=sum(os_[k]['moving_distance'] >= 2.0 for k in veh), bytes_per_target=(float(np.mean(nb)) if nb else None), bytes_total=int(sum(nb)), seconds_revised=dt, seconds_per_target=(dt / len(ids) if ids else None), seconds_ego_only=dt_ego,
                        ego_only_bytes=int(sum(np.asarray(v).nbytes for v in ego[0].values() if isinstance(v, np.ndarray))),
                        final_valid_idx_values=sorted({float(r['center_gt_final_valid_idx']) for r in recs}) if recs else [], last_gt_mask_values=sorted({bool(np.asarray(r['center_gt_trajs_mask'])[-1]) for r in recs}) if recs else [],
                        ego_only_final_valid_idx=float(ego[0]['center_gt_final_valid_idx']), ego_only_last_gt_mask=bool(np.asarray(ego[0]['center_gt_trajs_mask'])[-1]), targets_all_type_vehicle=all(int(r['center_objects_type']) == 1 for r in recs) if recs else None))
    (P / 'item3/item3_5_revised_config_measurement.json').write_text(json.dumps(dict(note='measured with the code as it actually executes (only_train_on_ego=False, object_type=[VEHICLE]); counts depend on future frames -> "读取 mini 训练标签的容量统计"', samples=out), indent=1)); print(json.dumps(out)[:1500])

if __name__ == '__main__': {'table': phase_table, 'compare': phase_compare}[sys.argv[1]]()
