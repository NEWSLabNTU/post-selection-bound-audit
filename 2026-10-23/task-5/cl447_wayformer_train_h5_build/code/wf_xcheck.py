#!/usr/bin/env python3
"""CL447 cross-model check (role XCHECK): Wayformer product vs the AutoBot root of the same batch (read-only both).

Checks, all read-only:
  1. file_list.pkl key sets are equal (group names carry batch_id + '_sample' + record index, so equal names mean the
     same records in the same native order);
  2. provenance.jsonl: every group maps to the same (scenario_id, center_objects_id) in both products;
  3. per record, every H5 dataset present in both with the SAME shape is compared under the v0.50 exact rule
     (verify_full_h5.exact_equal: dtype, shape, non-NaN bits incl. signed zero, NaN positions).  Datasets whose shape
     differs are listed with both shapes; a shape difference must involve only an agent dimension (15 vs 32) or a map
     dimension (256 vs 384 roads, 20 vs 30 points) to count as model-determined;
  4. counts: records, distinct scenarios, AutoBot training-order root key set (when given) equals the AutoBot root.
Writes one xcheck.json into the control-dir folder.  Exit 0 = written (judgement by the driver); 2 = error."""
import collections
import hashlib
import importlib.util
import json
import os
import pickle
import sys
from pathlib import Path

sys.dont_write_bytecode = True
MODEL_DIMS = {(15, 32), (256, 384), (20, 30)}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def load_bound(binding, name):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError(name + ' SHA mismatch')
    spec = importlib.util.spec_from_file_location(name, binding['path'])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prov_map(path):
    out = {}
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        row = json.loads(line)
        if row['group_name'] in out:
            raise ValueError('duplicate provenance group in ' + str(path))
        out[row['group_name']] = (row['scenario_id'], row['center_objects_id'])
    return out


def model_shape_diff(sa, sb):
    """True if the two shapes differ only in model-capacity dimensions (AutoBot value, Wayformer value)."""
    if len(sa) != len(sb):
        return False
    diffs = [(a, b) for a, b in zip(sa, sb) if a != b]
    return bool(diffs) and all(d in MODEL_DIMS for d in diffs)


def main(argv):
    plan_sha = os.environ['CL61_PLAN_SHA256']
    if sha_file(argv[1]) != plan_sha:
        raise ValueError('plan SHA mismatch')
    plan = json.loads(Path(argv[1]).read_text(encoding='utf-8'))['xcheck']
    V = load_bound(plan['verify_v22'], 'verify_full_h5')
    import h5py
    import numpy as np
    wf, ab = Path(plan['wayformer_root']), Path(plan['autobot_root'])
    wf_list = pickle.loads((wf / 'file_list.pkl').read_bytes())
    ab_list = pickle.loads((ab / 'file_list.pkl').read_bytes())
    result = {'schema': 'cl447-xcheck-v1', 'batch_id': plan['batch_id'], 'plan_sha256': plan_sha,
              'wayformer_root': str(wf), 'autobot_root': str(ab), 'verify_v22_sha256': plan['verify_v22']['sha256'],
              'autobot_file_list_sha256': sha_file(ab / 'file_list.pkl'), 'autobot_h5_size': (ab / '0.h5').stat().st_size}
    keys_equal = set(wf_list) == set(ab_list)
    result['keys'] = {'wayformer': len(wf_list), 'autobot': len(ab_list), 'equal': keys_equal,
                      'only_wayformer': sorted(set(wf_list) - set(ab_list))[:20],
                      'only_autobot': sorted(set(ab_list) - set(wf_list))[:20],
                      'same_order': list(wf_list) == list(ab_list)}
    if plan.get('autobot_trainorder_file_list'):
        to = pickle.loads(Path(plan['autobot_trainorder_file_list']).read_bytes())
        result['keys']['autobot_trainorder'] = len(to)
        result['keys']['trainorder_equal_autobot'] = set(to) == set(ab_list)
    pw, pa = prov_map(wf / 'provenance.jsonl'), prov_map(ab / 'provenance.jsonl')
    common = sorted(set(pw) & set(pa))
    pair_diff = [g for g in common if pw[g] != pa[g]]
    result['provenance'] = {'wayformer_lines': len(pw), 'autobot_lines': len(pa), 'common_groups': len(common),
                            'pair_differences': len(pair_diff), 'first_pair_differences': pair_diff[:20],
                            'scenarios_wayformer': len({v[0] for v in pw.values()}),
                            'scenarios_autobot': len({v[0] for v in pa.values()})}
    per_key = collections.defaultdict(collections.Counter)
    shapes = {}
    first_value_diff = []
    # v2: same groups, visited in file_list (write) order so both H5 files are read sequentially; sorted order was random on disk
    common_set = set(common)
    visit = [g for g in wf_list if g in common_set]
    if len(visit) != len(common):
        raise ValueError('visit order does not cover the common groups')
    result['visit_order'] = 'wayformer file_list order (v2)'
    with h5py.File(wf / '0.h5', 'r') as hw, h5py.File(ab / '0.h5', 'r') as ha:
        for g in visit:
            gw, ga = hw[g], ha[g]
            kw, ka = set(gw.keys()), set(ga.keys())
            if kw != ka:
                per_key['<key set>']['differ'] += 1
                if len(first_value_diff) < 20:
                    first_value_diff.append({'group': g, 'key': '<key set>', 'only_wf': sorted(kw - ka), 'only_ab': sorted(ka - kw)})
            for k in sorted(kw & ka):
                dw, da = gw[k], ga[k]
                if dw.shape != da.shape:
                    s = (tuple(da.shape), tuple(dw.shape))
                    shapes.setdefault(k, collections.Counter())[s] += 1
                    per_key[k]['shape_differs'] += 1
                    continue
                vw, va = dw[()], da[()]
                if isinstance(vw, bytes) or isinstance(va, bytes):
                    ok = vw == va
                else:
                    ok, _ = V.exact_equal(np.asarray(va), np.asarray(vw))
                per_key[k]['equal' if ok else 'differ'] += 1
                if not ok and len(first_value_diff) < 20:
                    first_value_diff.append({'group': g, 'key': k})
    shape_rows = {k: [{'autobot': list(s[0]), 'wayformer': list(s[1]), 'count': n,
                       'model_determined': model_shape_diff(s[0], s[1])} for s, n in c.items()] for k, c in shapes.items()}
    value_differ_keys = sorted(k for k, c in per_key.items() if c.get('differ'))
    non_model_shape = sorted(k for k, rows in shape_rows.items() if not all(r['model_determined'] for r in rows))
    result['records'] = {'compared_groups': len(common), 'per_key': {k: dict(c) for k, c in sorted(per_key.items())},
                         'shape_differences': shape_rows, 'value_differ_keys': value_differ_keys,
                         'non_model_shape_keys': non_model_shape, 'first_value_differences': first_value_diff}
    result['ok'] = (keys_equal and result['keys']['same_order'] and len(pw) == len(pa) == len(common) == len(wf_list)
                    and not pair_diff and not value_differ_keys and not non_model_shape
                    and result['keys'].get('trainorder_equal_autobot', True))
    data = json.dumps(result, sort_keys=True, default=str).encode('utf-8')
    with open(plan['output'], 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({'status': 'WRITTEN', 'ok': result['ok'], 'value_differ_keys': value_differ_keys,
                      'non_model_shape_keys': non_model_shape}), flush=True)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'status': 'ERROR', 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        raise SystemExit(2)
