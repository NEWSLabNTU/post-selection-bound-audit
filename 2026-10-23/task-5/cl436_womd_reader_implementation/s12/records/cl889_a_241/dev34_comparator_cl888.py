"""Run the archived and accepted entries serially on one generated, pinned fabricated cohort."""
import argparse
import copy
import csv
import json
import os
from pathlib import Path
import subprocess
from unittest.mock import patch

import numpy as np
from standin import cohort
from standin.dev_spine import bound_cfg

from a_exec_common import (BASE, PHASES, PKG, PY, SEEDS, TASK, bound, command, environment, invoke, linux,
                           load, path, put, read, ref, require)
from check_a_outputs import manifest
from cl888_rehearsal_capacity import AUDIT_HEADROOM, WRITE_LIMIT, measure

KEY = 'S_F0_action_row'


def inventory(root):
    return [ref(path(p, root)) for p in sorted(root.rglob('*')) if p.is_file()]


def make_fixture(root, spec):
    adapter = root / 'truth/STANDIN_TRUTH.npz'
    waves = ((root / 'noise/w1/gates', SEEDS[:2]), (root / 'noise/w2/gates', SEEDS[2:]))
    relocated = {adapter: root / 'adapter/ADAPTER.npz'}
    for directory, _ in waves:
        relocated[directory / 'GATE_PSEUDOTRUTH.json'] = directory / 'GATE_PSEUDO_REFERENCE.json'

    write = cohort.put
    size = measure()
    committed = max(size['written_bytes'], size['allocated_bytes'])

    def permitted(dest, data):
        nonlocal committed
        original = Path(dest)
        committed += (len(data) + 4095) // 4096 * 4096 + 4096
        require(committed < WRITE_LIMIT - AUDIT_HEADROOM, 'cl888_fixture_write_limit')
        return write(str(path(relocated.get(original, original), root)), data)

    def rebind(pair, original):
        old, digest = pair
        require(Path(old) == original, 'comparison_fixture_origin')
        replacement = bound({'path': str(relocated[original]), 'sha256': digest}, root)
        return [str(replacement), digest]

    rng = np.random.Generator(np.random.PCG64(spec['layout_seed']))
    with patch.object(cohort, 'put', permitted):
        cfg = cohort.make_cohort(str(root), cohort.default_layout(rng, spec['cached']),
                                 rng_seed=spec['generator_seed'], native_failures=spec['native_failures'],
                                 options={'cv_missing': tuple(spec['cv_missing'])})
    cfg['standin_truth'] = rebind(cfg['standin_truth'], adapter)
    for directory, seeds in waves:
        original = directory / 'GATE_PSEUDOTRUTH.json'
        for seed in seeds:
            gates = cfg['noise_gates'][str(seed)]
            gates['pseudo_reference_array'] = rebind(gates['pseudo_reference_array'], original)
    cfg['stages'] = ['arms', 'item12', 'noise', 'projection_sign']
    cfg['task_root'] = str(TASK)
    return cfg


def child_env(base_env, package):
    env = dict(base_env)
    entries = map(Path, env['PYTHONPATH'].split(os.pathsep))
    env['PYTHONPATH'] = os.pathsep.join(
        str(package / e.relative_to(PKG)) if e == PKG or PKG in e.parents else str(e) for e in entries)
    return env


def phases(package, cfg, work, env, cohort_root, inputs):
    run = work / 'run'
    work.mkdir()
    configured = dict(copy.deepcopy(cfg), **bound_cfg(str(package)))
    config = work / 'config.json'
    config_ref = put(config, configured)
    env = child_env(env, package)
    capture = {}
    for phase in PHASES:
        require(inventory(cohort_root) == inputs and bound(config_ref) == config, 'comparison_input_changed')
        out = work / f'{phase}.out'
        tail = ['joint'] if phase == 'joint' else ['seed', phase]
        if package == PKG and phase != 'joint':
            rec = invoke(command('exec/cl888_rehearsal_capacity.py', 'witness', config, run, phase), package, env, out)
            capture[phase] = rec['coverage']
        else:
            argv = [*command('exec/cl888_rehearsal_capacity.py', 'entry'), '--config', str(config), '--mode', 'standin',
                    '--root', str(run), *tail]
            with out.open('xb') as f:
                child = subprocess.run(argv, cwd=package, env=env, stdin=subprocess.DEVNULL, stdout=f,
                                       stderr=subprocess.STDOUT)
            require(child.returncode == 0, 'comparison_entry')
        for s in SEEDS if phase == 'joint' else (int(phase),):
            require(read(run / f'seed/{s}/INPUT_STATUS.json')['state'] == 'complete', 'comparison_seed_status')
    require((run / 'joint/DONE').is_file() and not (run / 'run/STOP.json').exists(), 'comparison_joint_status')
    return run, config_ref, capture


def products(root):
    admitted = {}
    folders = [(Path('seed') / str(s), False) for s in SEEDS] + [(Path('joint'), False)]
    if (root / 'pair').exists():
        folders.extend((p.relative_to(root), True) for p in sorted((root / 'pair').iterdir()) if p.is_dir())
    for folder, relative in folders:
        for file, digest in manifest(root, folder, relative).items():
            rel = path(file, root).relative_to(root)
            require(admitted.setdefault(rel, digest) == digest, 'comparison_duplicate_product')
    actual = {path(p, root).relative_to(root) for top in ('seed', 'pair', 'joint', 'shared')
              for p in (root / top).rglob('*') if p.is_file()}
    allowed_extra = {folder / basename for folder, _ in folders for basename in ('SHA256SUMS.txt', 'DONE')}
    require(set(admitted) <= actual and actual - set(admitted) <= allowed_extra, 'comparison_unmanifested_product')
    return admitted


def read_csv(p):
    with p.open(newline='', encoding='utf-8') as f:
        rows = list(csv.reader(f))
    require(len(rows) > 1 and all(len(row) == len(rows[0]) for row in rows), 'comparison_csv')
    return rows


def same_arm(left, right):
    require(right[0] == left[0] + [KEY] and [r[:-1] for r in right[1:]] == left[1:], 'comparison_legacy_arm')


def roster_negative(root):
    rosters = [read(root / f'seed/{s}/FINAL_IDS.json') for s in SEEDS]
    keys = ('ids', 'ordered_ids_sha256', 'fold_sha256', 'mapping_sha256', 'census', 'order_receipt', 'n')
    expected = [rosters[0][key] for key in keys]

    def validate(actual):
        require(all([r[key] for key in keys] == expected for r in actual), 'comparison_roster')

    validate(rosters)
    changed = dict(rosters[-1], fold_sha256='0' * 64)
    try:
        validate(rosters[:-1] + [changed])
    except ValueError:
        return
    raise ValueError('comparison_fold_negative_missing')


def compare(old, new):
    roster_negative(new)
    a, b = products(old), products(new)
    additions = set(b) - set(a)
    expected = {Path(f'seed/{s}/ENDPOINT_AGGREGATES.json') for s in SEEDS}
    expected.add(Path('joint/ENDPOINT_AGGREGATES.json'))
    require(set(a) <= set(b) and additions == expected, 'comparison_product_scope')
    negative = False
    for rel, digest in a.items():
        if rel.name == 'ARM_GAINS.csv':
            left, right = read_csv(old / rel), read_csv(new / rel)
            same_arm(left, right)
            changed = copy.deepcopy(right)
            col = changed[0].index('S0_ADE_mm')
            changed[1][col] = repr(float(changed[1][col]) + 0.001)
            try:
                same_arm(left, changed)
            except ValueError:
                negative = True
        elif rel.name == 'INPUT_STATUS.json':
            left, right = read(old / rel), read(new / rel)
            left.pop('seconds')
            right.pop('seconds')
            require(left == right, 'comparison_status')
        else:
            require(digest == b[rel], 'comparison_legacy_product')
    require(negative, 'comparison_negative_missing')
    return len(a)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('cases', type=Path)
    p.add_argument('cases_sha')
    p.add_argument('environment', type=Path)
    p.add_argument('environment_sha')
    p.add_argument('work', type=Path)
    a = p.parse_args()
    linux()
    require(Path(cohort.__file__).resolve() == BASE / 'standin/cohort.py', 'comparator_generator_origin')
    case = load(a.cases, a.cases_sha, 'CL436-A-immutable-cases-r5')
    env_ref = {'path': str(a.environment), 'sha256': a.environment_sha}
    env = environment(bound(env_ref))
    work = path(a.work)
    require(work == TASK / 'accept/compare', 'comparator_work_scope')
    work.mkdir()
    root = work / 'cohort'
    cfg = make_fixture(root, case['cohort'])
    inputs = inventory(root)
    input_ref = put(work / 'INPUTS.json', {'purpose': 'CL436-A-comparator-inputs-r5',
                   'cases': ref(a.cases), 'generator': ref(BASE / 'standin/cohort.py'), 'files': inputs})
    old, old_cfg, _ = phases(BASE, cfg, work / 'dev34', env, root, inputs)
    new, new_cfg, coverage = phases(PKG, cfg, work / 'dev35', env, root, inputs)
    require(inventory(root) == inputs, 'comparison_input_changed')
    require(all(any(v[k] for v in coverage.values()) for k in ('acted', 'fallback', 'submenu_offset')),
            'comparison_action_coverage')
    receipt = put(work / 'COMPARE_RECEIPT.json', {'status': 'pass', 'inputs': input_ref, 'dev34_config': old_cfg,
                  'dev35_config': new_cfg, 'checked_legacy_products': compare(old, new), 'action_coverage': coverage})
    print(json.dumps({'status': 'pass', 'receipt': receipt}, sort_keys=True), flush=True)
