import ast
import hashlib
import sys
from pathlib import Path

import numpy as np

import preread_resolution as run


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CORE = ROOT / 'cl224_policy_label_variants/v1_2/code/cl162/core.py'
REPORT = ROOT / 'cl162_policy_pipeline_code/code/cl162/report.py'
STATS = ROOT / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py'
FORBIDDEN_CALLS = {'Reporter', 'H5Truth', 'check_split', 'open_label_table', 'load_env', 'File', 'load_unlock'}
FORBIDDEN_IMPORTS = {'h5py', 'labels', 'scoring', 'ledger', 'model_adapter'}
FORBIDDEN_STRINGS = ('.h5', 'table_real', 'unlock/', 'cl887_flip', 'cl891_gain_by_flip')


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


source = (HERE / 'preread_resolution.py').read_text(encoding='utf-8')
inputs = [(source, (), None),
          (CORE.read_text(encoding='utf-8'), ('agg3', 'fsum_mean', 'ukey', 'sha256_file'), {'Dev': ('__init__', '_hcv')}),
          (REPORT.read_text(encoding='utf-8'), ('load_stat_inference',), {'Options': ('__init__', 'as_dict')}),
          (STATS.read_text(encoding='utf-8'), ('utf8_key', 'make_index_bundle', 'ratio_and_se', 'analyze_effect'), None)]
observed = forbidden([n for text, names, methods in inputs for n in selected(text, names, methods)])
print(f'Q1 entry and loaded paths: observed={observed}; expected=[]')
run.equal('Q1', observed, [])
observed = forbidden(selected(source + '\nH5Truth()\n'))
print(f'Q1 injected prohibited constructor: observed={observed}; expected=[\'H5Truth\']')
run.equal('Q1 one inserted forbidden call', observed, ['H5Truth'])

# Load the hashed registration module without loading Dev or a data input.
from importlib.util import module_from_spec, spec_from_file_location

run.equal('fixture registered stats digest', hashlib.sha256(STATS.read_bytes()).hexdigest(), run.SOURCE_HASHES['inputs/stat_inference.py'])
spec = spec_from_file_location('cl894_fixture_stat_inference', STATS)
si = module_from_spec(spec)
sys.modules[spec.name] = si
spec.loader.exec_module(si)

rows = [dict(city='one', vehicle_day=str(i), B=1.0, D=float(i * i + 1)) for i in range(8)]
seed = 20261021
with_seed = si.analyze_effect(rows, replicates=100, seed=seed)
with_bundle = si.analyze_effect(rows, replicates=100, seed=seed, bundle=si.make_index_bundle({'one': 8}, 100, seed))
binding = {'value': with_seed['theta_hat'], 'band': {'low': with_seed['ci_low'], 'high': with_seed['ci_high'],
                                                   'bootstrap_index_sha256': with_seed['bootstrap_index_sha256']}}
case('Q2 same registered bundle path', lambda: run.Analysis.comparison(None, 'fixture', with_seed['theta_hat'], with_bundle, binding), 'pass')
changed = si.make_index_bundle({'one': 8}, 100, seed + 1)
case('Q2 one seed digit changed', lambda: run.equal('Q2 bootstrap index', changed.sha256,
                                                   with_seed['bootstrap_index_sha256']), 'Q2 bootstrap index: observed=')
case('Q3 same order', lambda: run.align('fixture', ['a', 'b'], ['a', 'b']), 'pass')
case('Q3 swap two rows', lambda: run.align('fixture', ['b', 'a'], ['a', 'b']), "observed='b'; expected='a'")

acted = np.array([True, True, False])
case('Q4 group entirely acted', lambda: run.check_group(np.array([0, 1]), acted, 2, 'fixture'), 'pass')
case('Q4 one unacted member', lambda: run.check_group(np.array([0, 2]), acted, 2, 'fixture'), 'observed=1; expected=0')

def samples(include_repetition):
    tx = np.arange(40)
    return [run.replay_bytes(run.sample(tx, 7, [20261204, 20261006, 0, 0] + ([i] if include_repetition else [])),
                             [run.halfwidth(with_bundle)]) for i in range(5)]

expected = samples(True)
case('Q5 repeat full sequence', lambda: run.equal('Q5 exact prefix', samples(True) == expected, True), 'pass')
case('Q5 omitted repetition field', lambda: run.equal('Q5 exact prefix', samples(False) == expected, True), 'observed=False; expected=True')
