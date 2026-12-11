"""Bind production scope and the already registered T5/permutation window selection."""
from pathlib import Path

from prechecks_r2 import registered_id
from wfledger.storage import json_verified


PRODUCTION_SEEDS = {20261006, 20261007, 20261008}


def require_gpu_scope(request, bindings, cache_sha, index):
    controls = request['controls']
    proof = controls if request['step'] == 'model_check' else controls['input_preflight']
    inputs = json_verified(proof['path'], proof['sha256'])
    if inputs['checks'] != 'pass' or inputs['cache_sha256'] != cache_sha:
        raise ValueError('GPU work requires the matching label-free input acceptance')
    seed = int(request['seed'])
    dev = bindings['dev']
    rows = index['windows']
    if inputs['scope'] == 'rehearsal':
        if seed != 20261007:
            raise ValueError('the four-window rehearsal still binds seed 20261007')
        subset = json_verified(request['subset'], dev['rehearsal_sha256'])
        keys = ('recording_id', 'anchor_us', 'center_id')
        released = [{name: row[name] for name in keys} for row in subset]
        if len(released) != 4 or [row['key'] for row in rows] != released:
            raise ValueError('the rehearsal still binds the four signed windows in order')
        return
    if inputs['scope'] != 'full' or request['step'] == 'i2' or request.get('subset') is not None:
        raise ValueError('full cache and four-window diagnostics have different releases')
    if seed not in PRODUCTION_SEEDS:
        raise ValueError('production is restricted to the three registered seeds')
    if (index['bindings'] != inputs['bindings'] or index['bindings']['window_manifest_sha256'] != dev['windows']['sha256']
            or len(rows) != 2915 or inputs['coverage']['all']['n'] != len(rows)):
        raise ValueError('production requires the accepted frozen full cache')
    if seed == 20261008 and not request.get('third_checkpoint'):
        raise ValueError('seed 20261008 requires the separately bound final-checkpoint record')


def control_windows(controls, rows):
    proof = controls['input_preflight']
    inputs = json_verified(proof['path'], proof['sha256'])
    if inputs['scope'] == 'rehearsal':
        return rows
    if inputs['scope'] != 'full':
        raise ValueError('unknown forward-control scope')
    # Match the existing full forward_controls selection and order exactly.
    speed = json_verified(Path(proof['path']).with_name('SPEED_WINDOWS.json'), inputs['speed_sha256'])
    selected = [row['id'] for row in speed]
    available = {registered_id(row['key']): row for row in rows}
    if not selected or len(set(selected)) != len(selected) or any(key not in available for key in selected):
        raise ValueError('locked full forward-control windows differ from the accepted cache')
    return [available[key] for key in selected]
