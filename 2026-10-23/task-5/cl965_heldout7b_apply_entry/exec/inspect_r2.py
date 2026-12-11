"""Read back the CL965 rehearsal package and summarize only acceptance metadata."""

import collections
import json
import re
import sys
from pathlib import Path

import numpy as np

from handoff import digest


SYSTEMS = (20261006, 20261007, 20261008)
COMMON = {'schema', 'keys', 'alpha', 'recording', 'day', 'vehicle', 'city', 'date', 'eligibility', 'exposure', 'codes'}
ARMS = {'S0', 'C_med', 'calibration_fallback', 'N6', 'N6_1se', 'M1', 'M2', 'S', 'W_N6', 'W_S', 'A_S',
        'P_diff', 'cells', 'n6_pool_counts', 's_nonfinite', 'references'}
REFERENCES = {'H_cv', 'H_cv_tau0', 'G_direct', 'G_direct_forced', 'P_del'}


def observe(path, expected):
    measured = digest(path.read_bytes())
    if measured != expected:
        raise ValueError(f'rehearsal package digest mismatch for {path.name}')
    return {'observed_sha256': measured, 'expected_sha256': expected}


def inspect_package(root):
    package_path = root / 'package.json'
    package = json.loads(package_path.read_bytes())
    expected = {'common.npz', 'displacement/sha256.json', *(f'system_{system}.npz' for system in SYSTEMS)}
    if set(package['artifacts']) != expected or not package['rehearsal_passed'] or not package['staged_utc']:
        raise ValueError('P8 incomplete repertoire or failed rehearsal')
    digests = {name: observe(root / name, sha) for name, sha in package['artifacts'].items()}
    checks = json.loads((root / 'displacement/sha256.json').read_bytes())
    if set(checks) != {f'{system}.json' for system in SYSTEMS}:
        raise ValueError('P8 incomplete displacement package')
    digests.update({f'displacement/{name}': observe(root / 'displacement' / name, sha) for name, sha in checks.items()})
    with np.load(root / 'common.npz', allow_pickle=False) as pack:
        data = json.loads(pack['metadata'].tobytes())
        if set(data) != COMMON or len(data['keys']) != len(pack[data['alpha']['array']]):
            raise ValueError('P8 common identity fields')
    for system in SYSTEMS:
        with np.load(root / f'system_{system}.npz', allow_pickle=False) as pack:
            data = json.loads(pack['metadata'].tobytes())
            actions = data['actions']
            if (set(actions) != ARMS or set(actions['references']) != REFERENCES or not data['action_identity']
                    or not data['bindings']['ledger'] or not data['bindings']['fit_handoff']):
                raise ValueError('P8 system action or binding fields')
            m2 = actions['M2']
            mapping = pack[m2['mapping']['array']]
            if digest(mapping.astype('<i8', copy=False).tobytes()) != m2['map_sha256']:
                raise ValueError('P8 M2 map digest')
    return {'artifacts': digests, 'manifest_sha256': digest(package_path.read_bytes())}


def inspect_trace(path, root):
    categories = collections.Counter()
    application = root.parent
    cl131 = Path('/home/thsxw/cl131')
    allowed = {
        'isolated_input': application / 'input', 'apply_code': application / 'code', 'private': root,
        'frozen_code': cl131 / 'cl965_apply_entry/cl449_v5_frozen', 'policy_code': cl131 / 'policy_pipeline_v1_2_cl224/supp01/code',
        'features': cl131 / 'policy_pipeline_v1_0/features', 'cache': cl131 / 'formal_s20261007/cache_v2',
        'first_round': cl131 / 'policy_real_cl231/runs/own/final',
        **{f'ledger_s{system}': cl131 / f'formal_s{system}/ledger' for system in SYSTEMS},
    }
    exact_files = {application / 'synthetic_protected_target', application / 'code/apply_dev.py'}
    denied_probe = 0
    seen = set()
    with path.open(encoding='utf-8', errors='replace') as handle:
        for line in handle:
            if 'synthetic_protected_target' in line and 'EACCES' in line:
                denied_probe += 1
            hit = re.search(r'\)\s*=\s*\d+<(/[^>]+)>', line)
            if hit is None:
                continue
            opened = Path(hit.group(1).removesuffix(' (deleted)'))
            if opened in exact_files and opened.name == 'synthetic_protected_target':
                raise ValueError('P1 forbidden fixture file was opened')
            for category, prefix in allowed.items():
                if opened.is_relative_to(prefix):
                    categories[category] += 1
                    seen.add(opened)
                    break
            else:
                if any(opened.is_relative_to(Path(prefix)) for prefix in ('/usr', '/lib', '/etc', '/proc', '/sys', '/dev', '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')):
                    categories['runtime'] += 1
                else:
                    raise ValueError(f'P1 unexpected successful read path {opened}')
    if denied_probe == 0 or not all(categories[category] for category in ('isolated_input', 'features', 'cache', 'first_round', *(f'ledger_s{system}' for system in SYSTEMS))):
        raise ValueError('P1 audit coverage or denied fixture missing')
    return {'distinct_bound_paths': len(seen), 'observed_open_counts': dict(categories),
            'observed_probe_denied': denied_probe, 'expected_probe_denied': 1}


def main(root):
    verification = json.loads((root / 'verification.json').read_bytes())
    if not verification['synthetic_target_denied'] or verification['label_join_count'] != 0:
        raise ValueError('P1/P12 denied probe or label join count')
    p1 = inspect_trace(root / 'read.trace', root)
    p2 = {system: {'expected_fields': len(row['expected']), 'observed_matching': sum(
        row['observed'].get(field) == sha for field, sha in row['expected'].items())}
          for system, row in verification['parameter_sha256'].items()}
    print(json.dumps({'P1': p1, 'P2': p2, 'P8_dev': inspect_package(root),
                      'P8_synthetic': inspect_package(root / 'one_recording_per_day'),
                      'P9_P10': verification['reference_acceptance'], 'P11': verification['H_cv_tau0'],
                      'P12': {'expected_label_joins': 0, 'observed_label_joins': verification['label_join_count']}},
                     sort_keys=True))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
