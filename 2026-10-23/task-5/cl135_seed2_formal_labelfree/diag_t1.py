"""CL135 diagnosis (label-free, read-only): why T1 fails for one window.  Compares, field by field, the H5 ego
record (whitelisted input fields only) with the rows recomputed (a) ego-only with 8eb457b6, (b) native centres with
8eb457b6, (c) native centres with the CL133 writer 651d3030.  Prints counts of differing elements and, for
map_polylines, whether the multiset of polylines is equal.  No future field is opened; scene futures are zeroed."""
import importlib.util
import json
import sys

import numpy as np

from cl131 import cache_build as CB
from cl131 import native_rows as NR
from cl131.common import AGENT_FIELDS, PAST, T1_FIELDS, WINDOW_FIELDS

WIN, MANIFEST, WLIST, PROV, H5, RC, UR, BASE8, BASE6, SCENE_ROOT = sys.argv[1:11]


def load_cls(path, sha, name):
    if NR.sha256_file(path) != sha:
        raise SystemExit('sha mismatch ' + path)
    NR.install_namespace(UR, ('unitraj', 'unitraj.datasets', 'unitraj.utils'))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod.BaseDataset


def main():
    w = [x for x in CB.read_window_list(WLIST) if x['window_id'] == WIN][0]
    e = CB.read_manifest(MANIFEST)[(w['recording_id'], w['anchor_us'])]
    import os
    raw = NR.load_scene_bytes(os.path.join(SCENE_ROOT, os.path.basename(e['path'])), e['sha256'])
    scene, _ = NR.unpickle_scene(raw)
    sdc = str(scene['metadata']['sdc_id'])
    hist = NR.history_only(scene, PAST)
    prov = CB.read_provenance(PROV)[str(e['scenario_id'])]
    line = [p for p in prov if str(p['center_objects_id']) == sdc][0]
    slot_ids = [None if x is None else str(x) for x in line['slot_object_ids']]
    src = CB.H5InputSource(H5)
    h5 = src.read(line['group_name'], AGENT_FIELDS + WINDOW_FIELDS + ('center_objects_id', 'scenario_id'))
    rc = json.load(open(RC, encoding='utf-8'))
    out = {'window': WIN, 'scenario_id': e['scenario_id'], 'h5_group': line['group_name'], 'n_valid': line['n_valid_slots'],
           'centres_in_scene_provenance': len(prov), 'fields_opened': sorted({f for _, f in src.opened})}
    for label, path, sha, centers in (('ego_8eb457b6', BASE8, NR.PROVENANCE_BASE_DATASET_SHA256, 'ego'),
                                      ('native_8eb457b6', BASE8, NR.PROVENANCE_BASE_DATASET_SHA256, 'native'),
                                      ('native_651d3030', BASE6, '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7', 'native')):
        cls = load_cls(path, sha, 'diag_' + label)
        try:
            rec = NR.recompute(cls, rc, hist, sdc, centers=centers)
        except Exception as exc:
            out[label] = {'error': '%s: %s' % (type(exc).__name__, exc)}
            continue
        rb = CB.rebuild_s0(rec, slot_ids)
        res = {'centre_count': rec['center_count']}
        for f in T1_FIELDS:
            a, b = np.asarray(h5[f]), np.asarray(rb[f])
            if a.shape != b.shape or a.dtype != b.dtype:
                res[f] = 'shape/dtype %s %s vs %s %s' % (a.shape, a.dtype, b.shape, b.dtype)
                continue
            eq = (a == b) | (np.isnan(a) & np.isnan(b)) if a.dtype.kind == 'f' else (a == b)
            nd = int(eq.size - int(np.sum(eq)))
            res[f] = nd
        if res.get('map_polylines'):
            A = np.asarray(h5['map_polylines']).reshape(h5['map_polylines'].shape[0], -1)
            B = np.asarray(rb['map_polylines']).reshape(rb['map_polylines'].shape[0], -1)
            ka = sorted(r.tobytes() for r in A)
            kb = sorted(r.tobytes() for r in B)
            res['map_polyline_multiset_equal'] = ka == kb
            res['map_rows_differing'] = int(np.sum(np.any(A != B, axis=1)))
        out[label] = res
    src.close()
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
