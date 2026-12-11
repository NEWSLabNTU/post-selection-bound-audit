import ast
from math import fsum
from pathlib import Path

import numpy as np

from gain_by_flip_cell import closure, close, cl887, quintile_groups, summarize, weights


HERE = Path(__file__).resolve().parent
MODULES = {'csv', 'json', 'sys', 'collections', 'math', 'pathlib', 'numpy', 'count_overlap_r2', 'hashlib', 'io'}
FORBIDDEN = {'H5Truth', 'h5py', 'check_split', 'open_label_table', 'load_env'}


def forbidden(source):
    found = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found.update(n.name for n in node.names if n.name not in MODULES)
        if isinstance(node, ast.ImportFrom) and (node.level or node.module not in MODULES):
            found.add(str(node.module))
        if isinstance(node, ast.Name) and node.id in FORBIDDEN:
            found.add(node.id)
        if isinstance(node, ast.Attribute) and node.attr in FORBIDDEN:
            found.add(node.attr)
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if any(x in node.value.lower() for x in ('.h5', 'unlock', 'table_real', 'label_table')):
                found.add(node.value)
    return sorted(found)


def case(name, fn, expected):
    try:
        fn()
    except ValueError as err:
        observed = str(err)
    else:
        observed = 'pass'
    print(f'{name}: observed={observed!r}; expected={expected!r}')
    if expected not in observed or (expected == 'pass' and observed != 'pass'):
        raise SystemExit(1)


for file in ('gain_by_flip_cell.py', 'count_overlap_r2.py'):
    source = (HERE / file).read_text(encoding='utf-8')
    observed = forbidden(source)
    print(f'Q1 {file} observed={observed}; expected=[]')
    cl887.equal('Q1 source', observed, [])
    observed = forbidden(source + '\nH5Truth()\n')
    print(f'Q1 {file} injected observed={observed}; expected=[\'H5Truth\']')
    cl887.equal('Q1 injected call', observed, ['H5Truth'])

rows = [dict(window_id=str(i), vehicle_day=day, recording_id=rec)
        for i, (day, rec) in enumerate((('a', 'x'), ('a', 'x'), ('a', 'y'), ('b', 'z')))]
w = weights(rows)
vals = [8.0, 0.0, 4.0, 2.0]
case('Q2 hierarchical weights', lambda: close('Q2 U', fsum(w[str(i)] * v for i, v in enumerate(vals)), 3, 1e-6), 'pass')
case('Q2 equal-weight substitution', lambda: close('Q2 U', fsum(vals) / len(vals), 3, 1e-6), 'observed 3.5; expected 3')

records = [(0.5, '11', 0.5, (4.0, 2.0, 2.0)), (0.5, '00', 1.0, (2.0, 0.0, 2.0))]
expected = {'U': 3.0, 'U_switch': 1.0, 'U_within': 2.0}
cells = {'11': 1, '10': 0, '01': 0, '00': 1}
case('Q3 valid selected rows', lambda: summarize('fixture', records, 2, expected, cells), 'pass')
case('Q3 shift selected row from 10 to 11', lambda: cl887.check_selected('fixture', 11, 10, [1, 0], [2.0, 5.0], 1, 2.0),
     'observed 0; expected 1')
bad = records.copy()
bad[0] = (0.5, '10', 0.5, (4.0, 2.0, 2.0))
case('Q3 one window changes cell', lambda: summarize('fixture', bad, 2, expected, cells), 'Q3 fixture')

edges = [0, 1, 2, 3, 4, 5]
observed = quintile_groups([0, 1, 2, 3, 4, 5], edges).tolist()
print(f'Q4 edge membership observed={observed}; expected=[0, 0, 1, 2, 3, 4]')
cl887.equal('Q4 lower group for ties', observed, [0, 0, 1, 2, 3, 4])
case('Q4 groups with a boundary', lambda: closure('fixture', 6, 6, len(observed), 4.0, 4.0), 'pass')
case('Q4 omitted bound member', lambda: closure('fixture', 6, 6, len(observed) - 1, 4.0, 4.0), 'observed 5; expected 6')
