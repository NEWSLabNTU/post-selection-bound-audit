import ast
import hashlib
import sys
from pathlib import Path

import numpy as np

import excess_displacement as cl900
import preread_resolution as run


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CORE = ROOT / 'cl224_policy_label_variants/v1_2/code/cl162/core.py'
REPORT = ROOT / 'cl162_policy_pipeline_code/code/cl162/report.py'
STATS = ROOT / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py'
FORBIDDEN_CALLS = {'Reporter', 'H5Truth', 'check_split', 'open_label_table', 'load_env', 'File', 'load_unlock'}
FORBIDDEN_IMPORTS = {'h5py', 'labels', 'scoring', 'ledger', 'model_adapter'}
FORBIDDEN_STRINGS = ('.h5', 'table_real', 'unlock/')


def selected(source, top=(), methods=None):
    tree = ast.parse(source)
    if not top and methods is None:
        return tree.body
    out = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom)) or getattr(n, 'name', None) in top]
    if methods:
        for n in tree.body:
            if isinstance(n, ast.ClassDef) and n.name in methods:
                out.extend(x for x in n.body if isinstance(x, ast.FunctionDef) and x.name in methods[n.name])
    return out


def forbidden(nodes):
    hits = set()
    for part in nodes:
        for node in ast.walk(part):
            if isinstance(node, ast.Import):
                hits.update(n.name for n in node.names if n.name.split('.')[-1] in FORBIDDEN_IMPORTS)
            if isinstance(node, ast.ImportFrom) and (node.module or '').split('.')[-1] in FORBIDDEN_IMPORTS:
                hits.add(node.module)
            if isinstance(node, ast.Call):
                name = getattr(node.func, 'id', getattr(node.func, 'attr', None))
                if name in FORBIDDEN_CALLS:
                    hits.add(name)
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if any(token in node.value.lower() for token in FORBIDDEN_STRINGS):
                    hits.add(node.value)
    return sorted(hits)


def case(label, fn, expected):
    try:
        fn()
    except ValueError as err:
        observed = str(err)
    else:
        observed = 'pass'
    print(f'{label}: observed={observed!r}; expected={expected!r}')
    if expected not in observed or (expected == 'pass' and observed != 'pass'):
        raise SystemExit(1)


entry = (HERE / 'excess_displacement.py').read_text(encoding='utf-8')
helper = (HERE / 'preread_resolution.py').read_text(encoding='utf-8')
inputs = [(entry, (), None),
          (helper, ('align', 'equal', 'close', 'hashes', 'digest', 'avg_days', 'halfwidth'),
           {'Analysis': ('__init__', 'series', 'band', 'comparison')}),
          (CORE.read_text(encoding='utf-8'), ('agg3', 'fsum_mean', 'ukey', 'sha256_file'), {'Dev': ('__init__', '_hcv')}),
          (REPORT.read_text(encoding='utf-8'), ('load_stat_inference',), {'Options': ('__init__', 'as_dict')}),
          (STATS.read_text(encoding='utf-8'), ('utf8_key', 'make_index_bundle', 'ratio_and_se', 'analyze_effect'), None)]
observed = forbidden([n for text, names, methods in inputs for n in selected(text, names, methods)])
print(f'Q1 entry and reached definitions: observed={observed}; expected=[]')
run.equal('Q1', observed, [])
observed = forbidden(selected(entry + '\nH5Truth()\n'))
print(f'Q1 one injected call: observed={observed}; expected=[\'H5Truth\']')
run.equal('Q1 prohibited constructor', observed, ['H5Truth'])

from importlib.util import module_from_spec, spec_from_file_location

run.equal('fixture registered stats SHA', hashlib.sha256(STATS.read_bytes()).hexdigest(), run.SOURCE_HASHES['inputs/stat_inference.py'])
spec = spec_from_file_location('cl900_fixture_stat_inference', STATS)
si = module_from_spec(spec)
sys.modules[spec.name] = si
spec.loader.exec_module(si)
rows = [dict(city='one', vehicle_day=str(i), B=1.0, D=float(i * i + 1)) for i in range(8)]
seed = 20261021
default = si.analyze_effect(rows, replicates=100, seed=seed)
bound = si.analyze_effect(rows, replicates=100, seed=seed, bundle=si.make_index_bundle({'one': 8}, 100, seed))
reference = {'value': default['theta_hat'], 'band': {'low': default['ci_low'], 'high': default['ci_high'],
                                                     'bootstrap_index_sha256': default['bootstrap_index_sha256']}}
case('Q2 same band path', lambda: run.Analysis.comparison(None, 'fixture', default['theta_hat'], bound, reference), 'pass')
changed = si.make_index_bundle({'one': 8}, 100, seed + 1)
case('Q2 one changed seed digit', lambda: run.equal('Q2 bootstrap index', changed.sha256, default['bootstrap_index_sha256']),
     'Q2 bootstrap index: observed=')

d = np.array([0., 0., 0., 0., 10., 10., 10., 10., 10., 20.])
edge = float(np.quantile(d, .80))
expected = {'n': 1, 'U': 3.0}
case('Q3 equal displacement stays in lower group', lambda: cl900.check_group('fixture', int(cl900.top_group(d, edge).sum()), 3., expected), 'pass')
case('Q3 move equality upward', lambda: cl900.check_group('fixture', int((d >= edge).sum()), 3., expected), 'observed=6; expected=1')
case('Q4 aligned rows', lambda: run.align('fixture', ['a', 'b'], ['a', 'b']), 'pass')
case('Q4 exact acted membership', lambda: cl900.check_members('fixture', ['a', 'b'], ['a', 'b']), 'pass')
case('Q4 omitted acted window', lambda: cl900.check_members('fixture', ['a', 'b'], ['a']), "observed=(1, 0, ['b'], []); expected=(0, 0, [], [])")
case('Q4 arithmetic closure', lambda: run.close('Q4 fixture V', 2.5, 3.5 - .2 * 5), 'pass')


