"""Isolated parent-side protocol checks using the candidate's exact function bodies."""
import ast
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[1] / 'amendment04_revision09_candidate_r1' / 'amendment04'
AUTH = ('freeze', 'f' * 64, 'binding', 'b' * 64)
CASES = {
    'match': 'completed', 'one_byte_whitespace': 'stopped',
    'restored_bytes': 'completed', 'missing': 'stopped', 'disk_stopped': 'stopped',
    'pipe_stopped': 'stopped', 'eof': 'stopped', 'role': 'stopped',
    'seed': 'stopped', 'epsilon': 'stopped', 'freeze_sha256': 'stopped',
    'source_sha256': 'stopped',
}

def functions(root):
    names = {'cl286_truth.py': {'child_role', 'document_bytes'}, 'cl286_runtime.py': {'digest'}}
    ns = dict(hashlib=hashlib, json=json, Path=Path, run_role=None)
    for file, selected in names.items():
        tree = ast.parse((root / file).read_bytes())
        tree.body = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in selected]
        assert {node.name for node in tree.body} == selected
        exec(compile(tree, str(root / file), 'exec'), ns)
    return ns

def check(ns, directory, case, rc):
    directory.mkdir()
    receipt = dict(status='completed', role='A1', seed=7, epsilon=None,
                   freeze_sha256=AUTH[1], source_sha256=AUTH[3], opens=1)
    if case in ('role', 'seed', 'epsilon', 'freeze_sha256', 'source_sha256'):
        receipt[case] = {'role':'A2', 'seed':8, 'epsilon':0.1}.get(case, '0'*64)
    if case == 'pipe_stopped':
        receipt['status'] = 'stopped'
    body = ns['document_bytes'](receipt)
    path = directory / 'A1.actual.json'
    if case != 'missing':
        if case == 'disk_stopped':
            path.write_bytes(ns['document_bytes'](dict(receipt, status='stopped')))
        elif case in ('one_byte_whitespace', 'restored_bytes'):
            path.write_bytes(body[:-1] + b' ')
            if case == 'restored_bytes':
                path.write_bytes(body)
        else:
            path.write_bytes(body)
    pipe = Mock()
    pipe.recv.return_value = (dict(receipt), ['synthetic'])
    if case == 'eof':
        pipe.recv.side_effect = EOFError
    ns['interrupted_receipt'] = lambda *args: dict(receipt)
    ctx = Mock()
    ctx.Pipe.return_value = (pipe, Mock())
    ctx.Process.return_value.exitcode = rc
    ns['multiprocessing'] = SimpleNamespace(get_context=lambda _:ctx)
    returned, result = ns['child_role'](AUTH, None, 'A1', 7, None, directory)
    ctx.Process.return_value.join.assert_called_once()
    return returned, result

if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir()
    current, previous = functions(ROOT), functions(BASE)
    for case, expected in CASES.items():
        receipt, _ = check(current, folder / (case + '_nonzero'), case, 1)
        print(case, 'rc=1 expected=', expected, 'observed=', receipt['status'], 'exit=', receipt.get('child_exitcode'), flush=True)
        assert receipt['status'] == expected and receipt['child_exitcode'] == 1
        old = check(previous, folder / (case + '_old_zero'), case, 0)
        new = check(current, folder / (case + '_new_zero'), case, 0)
        same = current['document_bytes'](old) == current['document_bytes'](new)
        print(case, 'rc=0 expected identical observed=', same, flush=True)
        assert same
