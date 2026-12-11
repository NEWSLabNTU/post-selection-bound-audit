set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
import ast
from pathlib import Path
import hashlib
import json

root = Path('/mnt/evo/thsxw/cl436_a_dev35')
plan = (root / 'bindings/source_plan.json').read_bytes()
if hashlib.sha256(plan).hexdigest() != '4b5b6f6b7af64df70d64a603accdae9d57291fbef4f9ec5c4bade3d2b597bf31':
    raise SystemExit('source plan digest')
cfg = json.loads(plan)['inputs']
name, expected = cfg['excluded']
p = Path(cfg['formal_root']) / name
raw = p.read_bytes()
if hashlib.sha256(raw).hexdigest() != expected:
    raise SystemExit('source metadata digest')
rows = [json.loads(line) for line in raw.splitlines()]
source = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py')
message = 'index 0 is out of bounds for axis 0 with size 0'
if len(rows) != 9 or any((r['exception_type'], r['message'], r['file'], r['line'], r['function']) !=
                        ('IndexError', message, str(source), 197, '<listcomp>') for r in rows):
    raise SystemExit('producer exception identity mismatch')
if source.resolve(strict=True) != source or not source.is_file():
    raise SystemExit('producer code path alias')
code = source.read_bytes()
functions = [node for node in ast.walk(ast.parse(code))
             if isinstance(node, ast.FunctionDef) and node.name == 'find_true_segments']
if len(functions) != 1 or not any(isinstance(node, ast.ListComp) and node.lineno <= 197 <= node.end_lineno
                                  for node in ast.walk(functions[0])):
    raise SystemExit('producer frame is not inside registered function')
print(json.dumps({'status': 'pass', 'source_sha256': hashlib.sha256(code).hexdigest(), 'terminal_frame': '<listcomp>',
                  'enclosing_function': 'find_true_segments', 'line': 197, 'rows': len(rows),
                  'exact_empty_mask_error': True}, sort_keys=True))
PYEOF
