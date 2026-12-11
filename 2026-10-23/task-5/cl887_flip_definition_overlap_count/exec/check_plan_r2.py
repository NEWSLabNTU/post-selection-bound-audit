import ast
import sys
from pathlib import Path

import numpy as np


SCRIPT = Path(__file__).with_name('count_overlap_r2.py')
ALLOWED = {'csv', 'hashlib', 'io', 'json', 'numpy', 'pathlib', 'sys'}


def forbidden(source):
    tree = ast.parse(source)
    banned = {'H5Truth', 'check_split', 'open_label_table', 'h5py', 'load_env'}
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.update(n.name for n in node.names if n.name not in ALLOWED)
        if isinstance(node, ast.ImportFrom) and (node.level or node.module not in ALLOWED):
            found.add(str(node.module))
        if isinstance(node, ast.Name) and node.id in banned:
            found.add(node.id)
        if isinstance(node, ast.Attribute) and node.attr in banned:
            found.add(node.attr)
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if any(token in node.value.lower() for token in ('.h5', 'unlock', 'table_real', 'label_table')):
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


source = SCRIPT.read_text(encoding='utf-8')
observed = forbidden(source)
print(f'P1 source: observed={observed}; expected=[]')
if observed:
    raise SystemExit(1)
modified = forbidden(source + '\nH5Truth()\n')
print(f'P1 one call added: observed={modified}; expected=[\'H5Truth\']')
if modified != ['H5Truth']:
    raise SystemExit(1)
if len(sys.argv) > 1 and sys.argv[1] == '--source-only':
    raise SystemExit(0)

import count_overlap_r2 as count

m = np.array([1, 2])
d = np.array([2.0, 5.0])
case('P2 valid selected row', lambda: count.check_selected('fixture', 10, 10, m, d, 1, 2.0), 'pass')
case('P2 selected row +1', lambda: count.check_selected('fixture', 11, 10, m, d, 1, 2.0), 'observed 2; expected 1')
case('P2 distance beyond tolerance', lambda: count.check_selected('fixture', 10, 10, m, d, 1, 2.000002), 'expected 2.000002')
p = np.array([[0.1, 0.4, 0.4, 0.1, 0.0, 0.0]])
k = int(count.top_modes(p)[0])
for name in ('P3 CSV k0', 'P3 ledger k0', 'P4 replacement top1'):
    case(name + ' valid tie', lambda: count.equal(name, k, 1), 'pass')
    case(name + ' mutated stored index', lambda: count.equal(name, k, 2), 'observed 1; expected 2')
case('P5 selected closure', lambda: count.equal('P5 act coverage', count.summary([1, 0, 0, 1], 1)['n'], 2), 'pass')
case('P5 one selected window omitted', lambda: count.equal('P5 act coverage', count.summary([1, 0, 0, 0], 0)['n'], 2),
     'observed 1; expected 2')
case('P5 full closure', lambda: count.equal('P5 full count', count.summary([2, 0, 0, 2], 2)['n'], 4), 'pass')
case('P5 one replacement window omitted', lambda: count.equal('P5 full count', count.summary([2, 0, 0, 0], 0)['n'], 4),
     'observed 2; expected 4')

index = np.array([[0, 1, 2, 90], [0, 1, 3, 91], [1, 1, 2, 92]])
case('CL889 four-column layout', lambda: count.check_index_layout(index, [2, 1]), 'pass')
case('CL889 incorrect row count', lambda: count.check_index_layout(index[:-1], [2, 1]), 'observed 2; expected 3')
case('CL889 too few columns', lambda: count.check_index_layout(index[:, :2], [2, 1]), 'observed 2; expected at least 3')
index[1, 0] = 1
case('CL889 incorrect window in column zero', lambda: count.check_index_layout(index, [2, 1]), 'observed 1; expected 0')
