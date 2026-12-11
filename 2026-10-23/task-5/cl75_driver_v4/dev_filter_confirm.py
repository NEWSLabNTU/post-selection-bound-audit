#!/usr/bin/env python3
"""CL63 dev filter confirmation: runs inside the supervisor shell (role DEVFILTER); reads scenes, writes one file.

For every listed dev scene: SHA check, the native read_scenario, then BaseDataset.preprocess of the bound,
unpatched UniTraj base_dataset.py (c190bd89...) under the frozen AutoBot CONFIG, on an instance set up exactly
like W.native_write (AutoBotDataset.__new__, OmegaConf.create(CONFIG), is_validation False, starting_frame 0).
The frozen trajectory_filter is not modified: preprocess calls it as it does in the writer, and this script
only records what it was given and which track ids it returned.  Per-scene verdict for the scene's sdc track:
EGO_DROPPED / EGO_KEPT / FILTER_NOT_INVOKED / ERROR.  Interpretation belongs to the D-side dev judgement.
Exit 0 = result file written; 2 = rejected before any scene was read."""
import hashlib
import json
import os
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def _num(value):
    try:
        value = value.item()
    except AttributeError:
        pass
    return value if isinstance(value, (int, float, str, bool)) or value is None else str(value)


def confirm_scene(ds, read_scenario, scenario_root, scene):
    """One scene through the native preprocess; the frozen filter's verdict on the sdc track."""
    name, rel = scene['export_name'], scene['mapping_dir']
    path = Path(scenario_root) / rel / name
    if path.as_posix() != Path(scene['path']).as_posix() or os.path.realpath(path) != os.path.abspath(path):
        raise ValueError('scene path differs from the manifest or is not link-free: ' + name)
    before = os.stat(path)
    if sha_file(path) != scene['sha256']:
        raise ValueError('scene SHA differs from the manifest: ' + name)
    scenario = read_scenario(str(scenario_root), {name: rel}, name)
    after = os.stat(path)
    if (before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
        raise ValueError('scene changed during read: ' + name)
    metadata = scenario['metadata']
    if str(metadata['scenario_id']) != scene['scenario_id'] or str(metadata['sdc_id']) != scene['sdc_id']:
        raise ValueError('scenario_id/sdc_id differ from the manifest: ' + name)
    sdc = scene['sdc_id']
    captured = {}
    frozen = type(ds).trajectory_filter

    def observed(data):
        out = frozen(ds, data)
        captured['keys'] = [str(k) for k in out]
        summary = data['object_summary']
        ids = [str(k) for k in summary]
        if sdc in ids:
            row = summary[sdc] if sdc in summary else summary[list(summary)[ids.index(sdc)]]
            idx = ids.index(sdc)
            captured['sdc_input'] = {
                'type': _num(row.get('type')), 'valid_length': _num(row.get('valid_length')),
                'track_length': _num(row.get('track_length')), 'moving_distance': _num(row.get('moving_distance')),
                'valid_at_current': _num(data['track_infos']['trajs'][idx, data['current_time_index'], -1]),
                'current_time_index': _num(data['current_time_index'])}
        return out

    ds.trajectory_filter = observed  # instance attribute: preprocess's self.trajectory_filter(ret) lands here
    error = None
    try:
        ds.preprocess(scenario)
    except Exception as exc:
        error = '%s: %s' % (type(exc).__name__, exc)
    finally:
        del ds.trajectory_filter
    if 'keys' not in captured:
        verdict = 'ERROR' if error else 'FILTER_NOT_INVOKED'
    else:
        verdict = 'EGO_KEPT' if sdc in captured['keys'] else 'EGO_DROPPED'
    return {'export_name': name, 'scenario_id': scene['scenario_id'], 'sdc_id': sdc, 'verdict': verdict,
            'filter_invoked': 'keys' in captured, 'filter_returned_count': len(captured.get('keys', [])),
            'sdc_filter_input': captured.get('sdc_input'), 'preprocess_error': error}


def native_instance(plan):
    """Same package stubs and instance setup as W.native_write; unpatched bound base_dataset."""
    root = Path(plan['unitraj_root'])
    for rel, digest in plan['unitraj_source_sha256'].items():
        if sha_file(root / rel) != digest:
            raise ValueError('UniTraj source SHA mismatch: ' + rel)
    if plan['unitraj_source_sha256'].get('unitraj/datasets/base_dataset.py') != BASE_SHA:
        raise ValueError('the filter must come from the bound base_dataset c190bd89')
    e_dir = Path(plan['e_dir'])
    if sha_file(e_dir / 'run_dynamic_autobot_sample.py') != plan['writer_sha256']:
        raise ValueError('E writer SHA mismatch (CONFIG source)')
    sys.path.insert(0, str(e_dir))
    import run_dynamic_autobot_sample as W
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from omegaconf import OmegaConf
    ds = AutoBotDataset.__new__(AutoBotDataset)
    ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(W.CONFIG), False, 0
    return ds, base.read_scenario


def main(argv):
    plan_sha = os.environ['CL61_PLAN_SHA256']
    if sha_file(argv[1]) != plan_sha:
        raise ValueError('plan SHA mismatch')
    plan = json.loads(Path(argv[1]).read_text(encoding='utf-8'))['devfilter']
    if Path(sys.executable).resolve() != Path(plan['python']).resolve():
        raise ValueError('must run under the bound python')
    ds, read_scenario = native_instance(plan)
    rows = [confirm_scene(ds, read_scenario, plan['scenario_root'], scene) for scene in plan['scenes']]
    counts = {}
    for row in rows:
        counts[row['verdict']] = counts.get(row['verdict'], 0) + 1
    result = {'schema': 'cl63-dev-filter-confirmation-v1', 'batch_id': plan['batch_id'], 'plan_sha256': plan_sha,
              'native_base_sha256': BASE_SHA, 'entry_sha256': sha_file(__file__), 'scenes': len(rows),
              'verdict_counts': counts, 'rows': rows}
    with open(plan['output'], 'xb') as handle:
        handle.write(json.dumps(result, sort_keys=True).encode('utf-8'))
        handle.flush()
        os.fsync(handle.fileno())
    print(json.dumps({'status': 'WRITTEN', 'scenes': len(rows), 'verdict_counts': counts}, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'status': 'ERROR', 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        raise SystemExit(2)
