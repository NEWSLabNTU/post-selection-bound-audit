"""Local syntax/binding and selected existing basic checks; no kernel simulation."""
import ast
import difflib
import hashlib
import json
import locale
from pathlib import Path
import sys
import time
import unittest

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / 'real_candidate_v0_3'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='ascii')


def main():
    output = ROOT / 'local_basic_01'
    if output.exists(): raise FileExistsError('retain previous local evidence')
    output.mkdir()
    calls = []
    def audit(event, args):
        if event == 'socket.connect': raise PermissionError('no network in local checks')
        if event == 'subprocess.Popen':
            executable, argv = args[0], args[1]
            if executable: program = str(executable)
            elif isinstance(argv, str):
                program = argv.split('"', 2)[1] if argv.startswith('"') else argv.split(' ', 1)[0]
            else: program = str(argv[0])
            calls.append({'program': program, 'argv': argv})
            if Path(program).name.lower() not in ('ssh-keygen', 'ssh-keygen.exe'):
                raise PermissionError('only existing public-key lookup allowed')
    sys.addaudithook(audit)
    started = time.time_ns()
    manifest = json.loads((ROOT / 'FILES.json').read_text(encoding='utf-8'))
    before = {n: sha(ROOT / n) for n in manifest['files']}
    assert before == manifest['files']
    original = json.loads((ROOT / 'ORIGINALS_UNCHANGED.json').read_text())
    assert all(sha(OLD / n) == digest for n, digest in original['files'].items())
    changed = [n for n in before if before[n] != original['files'][n]]
    assert set(changed) == {'linux_kernel.py', 'contract.py', 'REQUEST.md', 'CALL_GRAPH.json'}
    compiled = []
    for path in sorted(ROOT.rglob('*.py')):
        compile(path.read_bytes(), str(path), 'exec')
        compiled.append(path.relative_to(ROOT).as_posix())
    old_tree = ast.parse((OLD / 'linux_kernel.py').read_text(encoding='utf-8'))
    tree = ast.parse((ROOT / 'linux_kernel.py').read_text(encoding='utf-8'))
    old_functions = {n.name: n for n in old_tree.body if isinstance(n, ast.FunctionDef)}
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    assert set(functions) - set(old_functions) == {'_pidfd_open', '_pidfd_send_signal'}
    # Normalize only the two approved call substitutions for exact AST comparison.
    class OriginalCalls(ast.NodeTransformer):
        def visit_Call(self, node):
            self.generic_visit(node)
            if isinstance(node.func, ast.Name) and node.func.id == '_pidfd_open':
                node.func = ast.Attribute(ast.Name('os', ast.Load()), 'pidfd_open', ast.Load())
                node.args.append(ast.Constant(0))
            elif isinstance(node.func, ast.Name) and node.func.id == '_pidfd_send_signal':
                node.func = ast.Attribute(ast.Name('signal', ast.Load()), 'pidfd_send_signal', ast.Load())
            return node
    for name, old in old_functions.items():
        current = OriginalCalls().visit(functions[name]) if name == 'reap_namespace' else functions[name]
        assert ast.dump(old) == ast.dump(current), name
    old_direct_calls = []
    for name in compiled:
        for node in ast.walk(ast.parse((ROOT / name).read_text(encoding='utf-8'))):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                if (node.func.value.id, node.func.attr) in (('os', 'pidfd_open'), ('signal', 'pidfd_send_signal')):
                    old_direct_calls.append({'file': name, 'line': node.lineno})
    assert not old_direct_calls
    science = {n: sha(ROOT / n) for n in before if n.startswith('comparison/')}
    assert all(digest == original['files'][n] for n, digest in science.items())
    import contract
    assert len(set(contract.UNITS.values())) == 10
    assert all('3488507d4ccd4f7c8dc8c106ec52a07b' in unit for unit in contract.UNITS.values())
    assert not list(ROOT.glob('USER_*_APPROVAL*'))
    assert not any((ROOT / ('execution_' + mode + '_attempt1')).exists() for mode in ('validation', 'real'))
    for mode in ('VALIDATION', 'REAL'):
        row = json.loads((ROOT / ('APPROVAL_PENDING_' + mode + '.json')).read_text())
        assert row['approved'] is False and row['server_execution_approved'] is False
        assert row['production_authorized'] is False and row['manifest_sha256'] == sha(ROOT / 'FILES.json')
        assert row['comparison_plan_sha256'] == sha(ROOT / 'comparison/COMPARISON_PLAN.json')
    names = [
        'tests_real.UnifiedEntryTests',
        'tests_launch.HostParserTests',
        'tests_launch.RecorderTests.test_actual_chinese_approval_semantics_and_ascii',
        'tests_local.ProtocolTests',
        'tests_revision.TerminalTests',
        'tests_real.ForwardTests.test_exact_counts_required',
        'tests_real.ForwardTests.test_difference_never_match',
        'tests_real.ForwardTests.test_scientific_modules_not_imported',
    ]
    with (output / 'stdout.txt').open('w', encoding='utf-8') as out, (output / 'stderr.txt').open('w', encoding='utf-8') as err:
        save = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = out, err
        try:
            result = unittest.TextTestRunner(stream=err, verbosity=2).run(
                unittest.defaultTestLoader.loadTestsFromNames(names))
        finally: sys.stdout, sys.stderr = save
    after = {n: sha(ROOT / n) for n in before}
    originals_ok = all(sha(OLD / n) == digest for n, digest in original['files'].items())
    record = {'started_ns': started, 'finished_ns': time.time_ns(), 'python': sys.version,
        'executable': sys.executable, 'preferred_encoding': locale.getpreferredencoding(False),
        'tests': result.testsRun, 'failures': len(result.failures), 'errors': len(result.errors),
        'selected_existing_tests': names, 'external_calls': calls,
        'compiled': compiled, 'old_direct_pidfd_calls': old_direct_calls,
        'existing_kernel_functions_equal_after_exact_two_call_normalization': True,
        'changed_manifest_files': changed, 'scientific_files_unchanged': science,
        'before_sha256': before, 'after_sha256': after, 'unchanged': before == after,
        'originals_unchanged': originals_ok, 'manifest_sha256': sha(ROOT / 'FILES.json'),
        'pidfd_native_or_mock_executed': False, 'SSH_or_SDK_executed': False,
        'exit_code': 0 if result.wasSuccessful() and before == after and originals_ok else 1}
    for name in ('stdout.txt', 'stderr.txt'): record[name + '_sha256'] = sha(output / name)
    dump(output / 'RESULT.json', record)
    differences = []
    for name in changed + ['FILES.json', 'APPROVAL_PENDING_VALIDATION.json', 'APPROVAL_PENDING_REAL.json']:
        differences.extend(difflib.unified_diff((OLD / name).read_text(encoding='utf-8').splitlines(True),
            (ROOT / name).read_text(encoding='utf-8').splitlines(True), fromfile='v0_3/' + name, tofile='v0_4/' + name))
    (ROOT / 'FINAL.diff').write_text(''.join(differences), encoding='utf-8')
    print(json.dumps({k: record[k] for k in ('tests', 'failures', 'errors', 'exit_code', 'unchanged', 'originals_unchanged', 'manifest_sha256')}))
    return record['exit_code']


if __name__ == '__main__':
    raise SystemExit(main())
