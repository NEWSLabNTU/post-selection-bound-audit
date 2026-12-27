"""Bind the unchanged numerical kernels of the CL286 freeze."""

import ast
from hashlib import sha256
from pathlib import Path

import numpy as np

from wfledger.history import AGENT_FIELDS


BASE = Path(__file__).resolve().parents[2] / 'cl286_noise_controls_execution/stageB/code'
FORWARD_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'
ANALYSIS_SHA = '8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b'


def exact_definitions(file, digest, constants, functions, names):
    path = BASE / file
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f'CL286 freeze bytes differ: {path}')
    nodes = ast.parse(raw, filename=str(path)).body
    selected = []
    for node in nodes:
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            selected.append(node)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id in constants:
                ast.literal_eval(node.value)
                selected.append(node)
    if len(selected) != len(constants) + len(functions):
        raise ValueError(f'CL286 named definitions differ: {path}')
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), names)
    return names


_kernels = exact_definitions(
    'cl286_forward.py', FORWARD_SHA,
    {'ROOT_SEED', 'EXP', 'AMPS', 'XY_FIELDS', 'LAST_FIELD'},
    {'n_angles', 'draw_vectors', 'shift_row', 'noise_moves', 'build_noise_rows'},
    {'np': np, 'AGENT_FIELDS': AGENT_FIELDS},
)
AMPS = _kernels['AMPS']
EXP = _kernels['EXP']
n_angles = _kernels['n_angles']
draw_vectors = _kernels['draw_vectors']
shift_row = _kernels['shift_row']
noise_moves = _kernels['noise_moves']
build_noise_rows = _kernels['build_noise_rows']
