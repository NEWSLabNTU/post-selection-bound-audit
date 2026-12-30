"""New synthetic check of the approved common projection and original pure fit."""

import ast
import hashlib
import json
import sys
import types
from dataclasses import replace
from pathlib import Path
from statistics import mean, median

import numpy as np


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parent))

from autobot_fit_h import ALPHAS, all_window_utility, fit_shared_target
from autobot_p12 import VIEWS
from original_math import load_original_math


def check(case, actual, expected):
    print(json.dumps({'case': case, 'observed': actual, 'expected': expected}, sort_keys=True), flush=True)
    if actual != expected:
        raise AssertionError(case)


def approved_intake():
    """Load the same already-bound projection definitions, without running the prior two-port check."""
    receipt = ROOT / 'cl_mainline_coord_resume_20261226/takeover/p12_two_ports_29h.py'
    raw = receipt.read_bytes()
    if hashlib.sha256(raw).hexdigest() != 'cffd7a9e92316383dfb7456519e35ec0f94596c007874f6e4842f701b45ce085':
        raise AssertionError('projection_review_identity')
    tree = ast.parse(raw)
    pins_node = next(n for n in tree.body if isinstance(n, ast.Assign)
                     and any(isinstance(k, ast.Name) and k.id == 'pins' for k in n.targets))
    pins = ast.literal_eval(pins_node.value)
    for name, code in (('exact16', '4129'), ('book16', '4128'), ('plane_29d', '4127'),
                       ('p12_bridge', '4125'), ('shared_target', '4126'), ('intake_h', '4081')):
        relative, expected = pins[code]
        p = ROOT / relative.replace('\\', '/')
        checked = p.read_bytes()
        if hashlib.sha256(checked).hexdigest() != expected:
            raise AssertionError('projection_program_identity')
        module = types.ModuleType(name)
        module.__file__ = str(p)
        sys.modules[name] = module
        exec(compile(checked.decode('utf-8-sig'), str(p), 'exec'), module.__dict__)
    return sys.modules['intake_h']


def synthetic(intake):
    axis = ('f4-synthetic', 'f1-synthetic', 'f3-synthetic', 'f0-synthetic', 'f2-synthetic', 'empty-synthetic')
    folds = (4, 1, 3, 0, 2, 0)
    positions = tuple(range(5))
    native_errors = {i: (2. ** i, 2. ** (i + 1)) for i in range(5)}
    tags = ('06', '07', '08')
    groups, features = [], []
    for seed_i, tag in enumerate(tags):
        group = []
        for i, (key, fold) in enumerate(zip(axis, folds)):
            slots = tuple(f'local-{j}' for j in range(15))
            outside = ('local-candidate',) if i in positions else ()
            acts = (('S0', None, None),) + tuple(('D', x, None) for x in slots[1:]) + tuple(
                ('R', x, candidate) for x in slots[1:] for candidate in outside)
            e = native_errors[fold] if i in positions else (100., 200.)
            top = np.tile(np.array([10. + i + e[0] + seed_i, -5. + e[1] - seed_i]), (len(acts), 30, 1))
            top[15:, :, 0] += 1.
            x = np.zeros(20)
            x[4] = 1. if i in positions else .75
            group.append(dict(key=key, fold=fold, slots=slots, outside=outside, actions=acts, top_m=top, x=x))
        groups.append((tag, tuple(group)))
        x_rep = np.zeros((len(positions), 36))
        x_rep[:, 20] = 1.
        features.append((tag, x_rep))
    projected = intake.project(dict(cell='AutoBot', axis=axis, columns=VIEWS['all'], seeds=tuple(groups)))
    sidecar = dict(columns=VIEWS['replacement'], positions=positions, keys=axis[:5],
                   folds=folds[:5], seeds=tuple(features))
    generation_calls = []

    def generator(cell, world):
        generation_calls.append(world)
        return tuple((key, 'synthetic-shared-anchor', np.tile([1000. * (10. + i), -5000.], (30, 1)))
                     for i, key in enumerate(cell.keys))

    target = intake.shared(projected, 'blank', generator)
    check('single_common_target_generation', generation_calls, ['blank'])
    return projected, sidecar, target, native_errors


def reject(case, want, invoke):
    try:
        invoke()
    except ValueError as exc:
        check(case, str(exc), want)
    else:
        raise AssertionError(case)


def main():
    intake = approved_intake()
    original = load_original_math(ROOT)
    cell, sidecar, target, errors = synthetic(intake)
    out = fit_shared_target(cell, sidecar, target, original)
    check('axis_and_support', [list(out['axis']), list(out['replaceable_positions'])],
          [list(cell.keys), [0, 1, 2, 3, 4]])
    check('all_window_denominator', all_window_utility([True, True, False], [0], [9.]), 4.5)

    for si, (tag, result) in enumerate(out['seeds']):
        none = (100. + si, 200. - si)
        check(f'seed_{tag}_native_and_p3_fallback',
              [result['native_error_m'][-1, 0].tolist(), result['correction_m'][-1, 0].tolist(),
               int(result['speed_p10'][-1]), int(result['speed_p3'][-1])],
              [list(none), [6. + si, 12. - si], 0, 1])
        for g in (0, 1):
            allowed = set(range(5)) - {0, g}
            expected = []
            for axis in range(2):
                residuals = [errors[j][axis] - median(errors[k][axis] for k in allowed - {j}) for j in allowed]
                expected.append(mean(residuals))
            i = sidecar['folds'].index(g)
            check(f'seed_{tag}_outer_0_fold_{g}_ridge',
                  [result['replaceable_prior_m'][0][alpha][i, 0].tolist() for alpha in ALPHAS],
                  [expected for _ in ALPHAS])
        check(f'seed_{tag}_rep_only', list(result['replaceable_prior_m'][0][ALPHAS[0]].shape), [5, 30, 2])

    changed = list(cell.records[0])
    i = sidecar['folds'].index(0)
    changed[i] = replace(changed[i], native=changed[i].native + 9000.)
    altered = replace(cell, records=(tuple(changed), *cell.records[1:]))
    again = fit_shared_target(altered, sidecar, target, original)['seeds'][0][1]
    check('held_out_perturbation',
          [np.array_equal(again['correction_m'][i], out['seeds'][0][1]['correction_m'][i]),
           np.array_equal(again['replaceable_prior_m'][0][ALPHAS[0]],
                          out['seeds'][0][1]['replaceable_prior_m'][0][ALPHAS[0]])], [True, True])
    reject('wrong_target_order', 'shared_target_order',
           lambda: fit_shared_target(cell, sidecar, tuple(reversed(target)), original))
    reject('all_20_columns_not_used_for_ridge', 'replaceable_feature_shape',
           lambda: fit_shared_target(cell, dict(sidecar, seeds=(('06', np.zeros((5, 20))),
                                                              *sidecar['seeds'][1:])), target, original))
    reject('wrong_feature_fold', 'replaceable_support',
           lambda: fit_shared_target(cell, dict(sidecar, folds=tuple(reversed(sidecar['folds']))),
                                     target, original))


if __name__ == '__main__':
    main()
