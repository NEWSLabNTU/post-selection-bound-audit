"""Local byte audit and isolated reproduction; no production imports or data."""
import ast
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

T5 = Path(__file__).resolve().parents[3]
P = T5 / 'cl770_cl417_eval_implementation/cl770_production_binding_prep_01'
OUT = Path(__file__).resolve().parent
def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):
    return json.loads(Path(p).read_bytes())
def require(ok, why):
    if not ok:
        raise ValueError(why)
def extract(path, name, scope):
    tree = ast.parse(path.read_bytes())
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), 'exec'), scope)
    return node

lock = load(P / 'PRODUCTION_SOURCE_LOCK_r2.json')
manifest = load(P / 'DELIVERY_MANIFEST_PRODUCTION_BINDING_01.json')
baseline = load(P / 'records/baseline.json')
checks = []
for name, row in lock['sources'].items():
    checks.append(dict(kind='source', path=name, expected=row['sha256'], observed=digest(P / name)))
for name, row in baseline['copies'].items():
    checks.append(dict(kind='inheritance', path=name, expected=row['sha256'], observed=digest(T5 / row['path'])))
for name, expected in manifest['files'].items():
    checks.append(dict(kind='delivery', path=name, expected=expected, observed=digest(P / name)))
assert all(c['expected'] == c['observed'] for c in checks)
scope = dict(Path=Path, require=require, digest=digest,
             evidence=SimpleNamespace(ARMS=('M_X','M_Y'), STAGES=('identity','f3','score','t6','reconcile','seal')))
def real(path, directory=False):
    require(path.is_dir() if directory else path.is_file(), 'synthetic fixture missing')
    return path
scope['real'] = real
extract(P / 'amendment01/workflow.py', 'pin', scope)
extract(P / 'formal_phases.py', 'producer_pins', scope)
fixture = OUT / 'synthetic_recovery_case'
fixture.mkdir(exist_ok=False)
before = scope['producer_pins'](fixture, 'first')
assert before == {'M_X': {}, 'M_Y': {}}
for stage in ('identity','f3','score','t6'):
    folder = fixture / 'first/M_X' / stage
    folder.mkdir(parents=True)
    (folder / 'receipt.json').write_text('{}', encoding='utf-8')
good = scope['producer_pins'](fixture, 'first')
assert len(good['M_X']) == 4
failed = fixture / 'first/M_X/reconcile'
failed.mkdir()
(failed / 'process.json').write_text('{"rc":1}', encoding='utf-8')
try:
    scope['producer_pins'](fixture, 'first')
except ValueError as exc:
    refusal = str(exc)
else:
    raise AssertionError('counterexample did not reproduce')
tree = ast.parse((P / 'formal_phases.py').read_bytes())
run = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run_arm')
pins_line = next(n.lineno for n in run.body if isinstance(n, ast.Assign) and 'producer_pins' in ast.unparse(n))
offline_line = next(n.lineno for n in run.body if isinstance(n, ast.If) and ast.unparse(n.test) == "phase == 'offline_reconcile'")
assert pins_line < offline_line
report = dict(status='PASS_REPRODUCED_BLOCKER', source_count=len(lock['sources']), inherited_count=len(baseline['copies']),
              manifest_count=len(manifest['files']), checks=checks,
              reproduction=dict(healthy_partial_chain_receipts=4, failed_stage='reconcile',
                 expected='stage artifact escaped the restricted root', observed=refusal,
                 producer_pins_line=pins_line, offline_branch_line=offline_line,
                 scope='Exact producer_pins and pin AST; synthetic directory; real() directory guard substituted. Not an end-to-end or target test.'),
              report_sha256=digest(P/'REPORT_CL770_PRODUCTION_BINDING_PREP_01.md'))
assert refusal == report['reproduction']['expected']
(OUT/'AUDIT_PREPARATION.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='checks'}, indent=2))
