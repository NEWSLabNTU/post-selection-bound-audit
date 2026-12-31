"""Bind the original, pure calibration and ridge pieces without a legacy entry."""

import ast
import hashlib
import itertools
from pathlib import Path
from types import SimpleNamespace

import numpy as np


KERNEL = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298'
PORT = 'cl279_womd_analysis_port/port/analysis_core.py'


def _bind(root, relative, expected_sha, names, **dependencies):
    path = root / relative
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_sha:
        raise ValueError('original_math_identity')
    tree = ast.parse(raw, filename=str(path))
    wanted = set(names.split())
    body = []
    seen = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            name = node.name
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
        else:
            continue
        if name in wanted:
            body.append(node)
            seen.add(name)
    if seen != wanted or len(body) != len(wanted):
        raise ValueError('original_math_symbols')
    scope = {'np': np, **dependencies}
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path), 'exec'), scope)
    return SimpleNamespace(**{name: scope[name] for name in wanted})


def load_original_math(workspace):
    """Read the named ordinary sources by digest, bind only the selected definitions."""
    root = Path(workspace)
    c = _bind(root, f'{KERNEL}/cl240_core.py',
              '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
              'SPEED_CUTS speed_tier')
    p = _bind(root, f'{KERNEL}/cl243_core.py',
              '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
              'DECILES stratum_p3 decile_cuts stratum_p10 three_level_mean build_prior', C=c)
    q = _bind(root, f'{KERNEL}/cl244_core.py',
              '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
              'stratum_median Ridge')
    z = _bind(root, f'{KERNEL}/cl245_core.py',
              'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb',
              'N_FOLDS all_keys resid_key model_key lookup', itertools=itertools)
    a = _bind(root, PORT, '7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267',
              'correction_tables', P=p, Q=q, Z=z)
    return SimpleNamespace(p=p, q=q, z=z, corrections=a.correction_tables)
