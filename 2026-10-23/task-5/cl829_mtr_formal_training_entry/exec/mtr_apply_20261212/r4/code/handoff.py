"""Read the frozen CL449 deployment fields, including the independent CG(F0) fit."""

import hashlib
import json
import math
import struct

import numpy as np


def digest(data):
    return hashlib.sha256(data).hexdigest()


FIELDS = {
    'cmed.p10_cuts': ('<f8', (9,)),
    'cmed.p10_occupied': ('|i1', (10,)),
    'cmed.p10_count': ('<i8', (10,)),
    'cmed.p10_median': ('<f8', (10, 30, 2)),
    'cmed.p3_cuts': ('<f8', (2,)),
    'cmed.p3_occupied': ('|i1', (3,)),
    'cmed.p3_count': ('<i8', (3,)),
    'cmed.p3_median': ('<f8', (3, 30, 2)),
    'n6.kappa': ('<f8', (1,)),
    'n6.layer_occupied': ('|i1', (10,)),
    'n6.V': ('<f8', (10, 30, 2)),
    'n6.b_mm': ('<f8', (10,)),
    's.lam': ('<f8', (1,)),
    'cg.lam': ('<f8', (1,)),
    'cg.kappa': ('<f8', (1,)),
    'n6_1se.defined': ('|i1', (1,)),
    'n6_1se.m': ('<i8', (1,)),
    'n6_1se.reason': ('|i1', (1,)),
    'n6_1se.se_mm': ('<f8', (1,)),
    'n6_1se.tau': ('<f8', (1,)),
    'n6_1se.grid': ('<i8', (1,)),
    'n6_1se.row': ('<i8', (1,)),
    'pdiff.mean': ('<f8', (20,)),
    'pdiff.sd': ('<f8', (20,)),
    'pdiff.const_mask': ('|i1', (20,)),
    'pdiff.n_updates': ('<i8', (1,)),
    'pdiff.state.net.0.weight': ('<f4', (20,)),
    'pdiff.state.net.0.bias': ('<f4', (20,)),
    'pdiff.state.net.1.weight': ('<f4', (64, 20)),
    'pdiff.state.net.1.bias': ('<f4', (64,)),
    'pdiff.state.net.3.weight': ('<f4', (32, 64)),
    'pdiff.state.net.3.bias': ('<f4', (32,)),
    'pdiff.state.net.5.weight': ('<f4', (1, 32)),
    'pdiff.state.net.5.bias': ('<f4', (1,)),
}
for arm in ('n6', 's', 'cg'):
    FIELDS.update({f'{arm}.{name}': layout for name, layout in {
        'mu': ('<f8', (36,)), 'safe_sd': ('<f8', (36,)), 'keep': ('|i1', (36,)),
        'ybar': ('<f8', (60,)), 'beta': ('<f8', (36, 60)),
        'alpha': ('<f8', (1,)), 'tau': ('<f8', (1,)),
        'grid': ('<i8', (1,)), 'row': ('<i8', (1,)),
    }.items()})
for arm in ('m1', 'm2'):
    FIELDS.update({f'{arm}.ref_n6_{name}': FIELDS[f'n6.{name}'] for name in ('grid', 'row', 'tau')})


class HandoffError(ValueError):
    pass


def load(data, expected_sha):
    """Check the complete bytes and decode only the deployment field views."""
    if digest(data) != expected_sha or len(data) < 16 or data[:8] != b'CL449HO1':
        raise HandoffError('handoff digest or magic')
    (meta_bytes,) = struct.unpack_from('<Q', data, 8)
    if meta_bytes != 1 << 17 or len(data) < 16 + meta_bytes:
        raise HandoffError('handoff metadata length')
    meta = json.loads(data[16:16 + meta_bytes].decode('ascii'))
    blob = memoryview(data)[16 + meta_bytes:]
    if (meta['schema'], meta['byte_order'], meta['blob_sha256']) != ('cl449-handoff-v1', 'little', digest(blob)):
        raise HandoffError('handoff schema, byte order or blob digest')
    arrays = {}
    layout = {}
    offset = 0
    for item in meta['arrays']:
        key, dtype, shape = item['key'], item['dtype'], tuple(item['shape'])
        size = item['nbytes']
        if key in layout or item['offset'] != offset or not 0 < size <= len(blob) - offset:
            raise HandoffError(f'{key}: invalid byte extent')
        layout[key] = (dtype, shape)
        if key in FIELDS:
            if layout[key] != FIELDS[key] or size != math.prod(shape) * np.dtype(dtype).itemsize:
                raise HandoffError(f'{key}: layout {layout[key]!r}, expected {FIELDS[key]!r}')
            arrays[key] = np.frombuffer(blob, dtype=dtype, count=math.prod(shape), offset=offset).reshape(shape)
        offset += size
    if offset != len(blob):
        raise HandoffError('handoff trailing bytes')
    missing = sorted(FIELDS.keys() - arrays.keys())
    if missing:
        raise HandoffError(f'missing fields {missing!r}')

    identity = meta['identity']
    f0, pdiff = identity['f0_columns'], identity['pdiff_columns']
    if len(f0) != 36 or len(set(f0)) != 36 or len(pdiff) != 20 or pdiff != f0[:20]:
        raise HandoffError('identity.f0_columns or identity.pdiff_columns')
    for key in ('entry_version', 'frame_order', 'first_round_references', 'code_manifest_sha256', 'binding_sha256'):
        if not isinstance(identity[key], str) or not identity[key]:
            raise HandoffError(f'identity.{key}')
    if type(identity['system']) is not int or identity['mode'] not in ('real', 'standin'):
        raise HandoffError('identity.system or identity.mode')
    for key in ('run_id', 'sha256'):                    # MTR handoffs name the run; AutoBot's named the checkpoint file
        if not isinstance(identity['checkpoint'][key], str) or not identity['checkpoint'][key]:
            raise HandoffError(f'identity.checkpoint.{key}')
    if not isinstance(meta['interpretation']['pdiff'], str) or not meta['interpretation']['pdiff']:
        raise HandoffError('interpretation.pdiff')
    return arrays, identity, {key: layout[key] for key in sorted(FIELDS)}


def validate_binding_values(arrays):
    """Keep inherited gates and the optional arm's null encoding exact."""
    if arrays['cg.kappa'][0] != 0.0:
        raise HandoffError('CG(F0) requires kappa zero')
    for arm in ('m1', 'm2'):
        for name in ('row', 'grid', 'tau'):
            if arrays[f'{arm}.ref_n6_{name}'].tobytes() != arrays[f'n6.{name}'].tobytes():
                raise HandoffError(f'{arm}.ref_n6_{name}: differs from N6')
    one = {key.split('.')[1]: value[0] for key, value in arrays.items() if key.startswith('n6_1se.')}
    if one['defined'] == 1:
        valid = one['m'] >= 2 and one['reason'] == 0 and np.isfinite(one['se_mm']) and not np.isnan(one['tau'])
        valid = valid and 1 <= one['grid'] <= 12 and 0 <= one['row'] < 420
    else:
        valid = (one['defined'] == 0 and 0 <= one['m'] < 2 and one['reason'] == 1
                 and np.isnan(one['se_mm']) and np.isnan(one['tau']) and one['grid'] == one['row'] == -1)
    if not valid:
        raise HandoffError('n6_1se: inconsistent status and fields')
    if arrays['pdiff.n_updates'][0] != 3000:
        raise HandoffError('pdiff.n_updates differs from the registered deployment step')
