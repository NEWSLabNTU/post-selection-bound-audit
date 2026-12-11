"""Stage 1 private outputs and frozen CL949 prelabel invocation."""

import json
import math
import os
from collections import Counter
from datetime import datetime, timezone

import numpy as np

from handoff import digest


def windows_for(batch, windows_type):
    day_recording = list(zip(zip(batch.city, batch.day), batch.recording))
    windows_per_recording = Counter(day_recording)
    recordings_per_day = Counter(day for day, _ in windows_per_recording)
    denominator = np.array([len(recordings_per_day) * recordings_per_day[day] * windows_per_recording[day, rec]
                            for day, rec in day_recording], dtype=np.float64)
    return windows_type(batch.keys, 1.0 / denominator, batch.recording, batch.day, batch.city, batch.vehicle, batch.date)


def write_package(path, body):
    arrays = {}

    def encode(value):
        if isinstance(value, np.ndarray):
            key = f'a{len(arrays)}'
            arrays[key] = value
            return {'array': key}
        if isinstance(value, np.generic):
            return encode(value.item())
        if isinstance(value, float) and not math.isfinite(value):
            return {'float': value.hex()}
        if isinstance(value, (tuple, list)):
            return [encode(entry) for entry in value]
        if isinstance(value, dict):
            return {key: encode(entry) for key, entry in value.items()}
        return value

    metadata = json.dumps(encode(body), ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)
    arrays['metadata'] = np.frombuffer(metadata.encode('utf-8'), dtype=np.uint8)
    with path.open('xb') as destination:
        np.savez(destination, **arrays)
    return digest(path.read_bytes())


def validate_m2(actions):
    m2 = actions['M2']
    if m2['map_sha256'] != digest(m2['mapping'].astype('<i8', copy=False).tobytes()):
        raise ValueError('M2 original-index digest mismatch')


def stage(batch, eligibility, exposure, systems, root, code_digests, prelabel, windows_type):
    """Write the rehearsal package; return only the joint prelabel bit."""
    if tuple(eligibility['keys']) != batch.keys or not eligibility['coverage_digest']:
        raise ValueError('common eligible keys and producer coverage receipt differ')
    if not all(name in exposure for name in ('daily_flags', 'tight_hit_keys', 'wide_hit_keys', 'pipeline_sha256')):
        raise ValueError('exposure binding is incomplete')
    if not set(exposure['tight_hit_keys']) <= set(exposure['wide_hit_keys']) <= set(batch.keys):
        raise ValueError('exposure keys are inconsistent with the common universe')
    windows = windows_for(batch, windows_type)
    day_keys = set(zip(batch.city, batch.day))
    if {tuple(flags['day']) for flags in exposure['daily_flags']} != day_keys:
        raise ValueError('exposure day coverage')
    common = {'schema': 'cl965-stage1-rehearsal-v1', 'keys': batch.keys, 'alpha': windows.alpha,
              'recording': batch.recording, 'day': batch.day, 'vehicle': batch.vehicle,
              'city': batch.city, 'date': batch.date, 'eligibility': eligibility, 'exposure': exposure,
              'codes': code_digests}
    manifest = {'common.npz': write_package(root / 'common.npz', common)}
    inputs = {}
    for system, entry in systems.items():
        validate_m2(entry['actions'])
        file = f'system_{system}.npz'
        manifest[file] = write_package(root / file, {name: entry[name] for name in ('actions', 'bindings', 'action_identity')})
        inputs[system] = (windows, entry['bindings']['ledger'], entry['displacement'])
    output = root / 'displacement'
    output.mkdir(mode=0o700)
    passed = prelabel.seal_prelabel(inputs, output, code_digests)
    checks = {}
    for system in systems:
        body = json.loads((output / f'{system}.json').read_bytes())
        checks[str(system)] = ('input_failure' if 'input_failure' in body['checks'] else
                               'pass' if all(body['checks'].values()) else 'check_failure')
    manifest['displacement/sha256.json'] = digest((output / 'sha256.json').read_bytes())
    index = {'artifacts': manifest, 'prelabel_status': checks, 'rehearsal_passed': passed,
             'staged_utc': datetime.now(timezone.utc).isoformat(timespec='seconds')}
    with (root / 'package.json').open('x', encoding='utf-8') as handle:
        json.dump(index, handle, sort_keys=True, separators=(',', ':'))
    return passed
