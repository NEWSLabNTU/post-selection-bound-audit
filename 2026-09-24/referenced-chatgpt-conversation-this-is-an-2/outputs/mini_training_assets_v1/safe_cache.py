"""Decode trusted existing NumPy caches without constructing SDK objects."""
import io
import zlib
import numpy as np
from ._restricted_pickle import metadata_load
from .common import array_record, digest, integer, require, token


def read_rows(path):
    discarded = set()
    with path.open('rb') as f:
        rows = metadata_load(f, discarded)
    require(isinstance(rows, (list, tuple)) and len(rows) > 0, 'Expected nonempty cache list/tuple')
    return rows, discarded


def decode(value, discarded=None):
    if isinstance(value, (bytes, bytearray)):
        value = metadata_load(io.BytesIO(zlib.decompress(value)), discarded)
    require(isinstance(value, dict), 'Expected a cached mapping')
    return value


def inspect_row(value, index):
    key = value.get('scenario_token', value.get('token'))
    key = token(key)
    if value.get('scenario_token') is not None and value.get('token') is not None:
        require(token(value['scenario_token']) == token(value['token']), 'Conflicting scene tokens')
    iteration = None if value.get('iteration') is None else integer(value['iteration'], 'iteration')
    stamp = None if value.get('timestamp_us') is None else integer(value['timestamp_us'], 'timestamp_us', True)
    arrays = {name: array_record(value[name]) for name in ('agents', 'matrix', 'labels')}
    a, m, y = (np.asarray(value[name]) for name in ('agents', 'matrix', 'labels'))
    require(a.ndim == 3 and a.shape[0] > 0 and a.shape[1:] == (20, 9), 'Expected agents [A,20,9]')
    require(m.ndim == 3 and m.shape[1:] == (20, 32), 'Expected matrix [S,20,32]')
    require(y.ndim == 2 and y.shape[0] == 30 and y.shape[1] in (2, 3), 'Expected labels [30,2 or 3]')
    record = {'index': index, 'scenario_token': key, 'iteration': iteration, 'timestamp_us': stamp,
              'arrays': arrays, 'tensor_payload_sha256': digest(arrays)}
    if value.get('ego_global_pose') is not None:
        pose = np.asarray(value['ego_global_pose'])
        require(pose.shape == (3,) and np.isfinite(pose).all(), 'Invalid saved global ego pose')
        record['ego_global_pose'] = pose.tolist()
    return record
