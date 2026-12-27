"""Per-field digest used on both hosts (CL1014-01 P4). Pure numpy + h5py; no other import."""
import hashlib, json
import numpy as np

FIELDS = ('scenario_id', 'obj_trajs', 'obj_trajs_mask', 'track_index_to_predict', 'obj_trajs_pos',
          'obj_trajs_last_pos', 'center_objects_world', 'center_objects_id', 'center_objects_type', 'map_center',
          'map_polylines', 'map_polylines_mask', 'map_polylines_center', 'dataset_name')


def field_digest(field, value):
    data = np.asarray(value)
    if data.dtype.hasobject:
        raise ValueError('object dtype in field %s' % field)
    h = hashlib.sha256()
    h.update(json.dumps([field, data.dtype.str, list(data.shape), int(data.nbytes)], separators=(',', ':')).encode('ascii') + b'\n')
    h.update(np.ascontiguousarray(data).tobytes(order='C'))
    return h.hexdigest()


def group_digests(group):
    return {f: field_digest(f, group[f][()]) for f in FIELDS}
