"""Bounded local checks only: syntax, exact delta, pure criteria and send boundary."""
import ast
import copy
import difflib
import hashlib
import json
import locale
from pathlib import Path
import sys
import time
import unittest

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / 'real_candidate_v0_4'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='ascii')


def functions(path):
    return {n.name: n for n in ast.parse(path.read_text(encoding='utf-8')).body
            if isinstance(n, ast.FunctionDef)}


def same_except_v7(old, new):
    """Only the single fixed supervisor-case block is permitted to differ."""
    target = ast.dump(ast.parse("case == 'V7_SUPERVISOR'", mode='eval').body)
    original = [n for n in ast.walk(old) if isinstance(n, ast.If) and ast.dump(n.test) == target]
    assert len(original) == 1
    class Restore(ast.NodeTransformer):
        count = 0
        def visit_If(self, node):
            if ast.dump(node.test) == target:
                self.count += 1
                return copy.deepcopy(original[0])
            return self.generic_visit(node)
    restore = Restore()
    normalized = restore.visit(copy.deepcopy(new))
    assert restore.count == 1
    assert ast.dump(old) == ast.dump(normalized), old.name


def main():
    output = ROOT / 'local_basic_01'
    if output.exists(): raise FileExistsError('preserve old evidence')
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
            calls.append({'program':program,'argv':argv})
            if Path(program).name.lower() not in ('ssh-keygen','ssh-keygen.exe'):
                raise PermissionError('only read-only registered public host key lookup allowed')
    sys.addaudithook(audit)
    started = time.time_ns()
    old_manifest = json.loads((OLD/'FILES.json').read_text(encoding='utf-8'))
    manifest = json.loads((ROOT/'FILES.json').read_text(encoding='utf-8'))
    before = {n:sha(ROOT/n) for n in manifest['files']}
    assert before == manifest['files']
    assert all(sha(OLD/n) == h for n,h in old_manifest['files'].items())
    changed = [n for n in before if before[n] != old_manifest['files'][n]]
    expected = {'contract.py','linux_kernel.py','remote.py','validation_entry.py',
                'tests_revision.py','tests_local.py','REQUEST.md','CALL_GRAPH.json'}
    assert set(changed) == expected, changed
    compiled = []
    for path in sorted(ROOT.rglob('*.py')):
        compile(path.read_bytes(),str(path),'exec')
        compiled.append(path.relative_to(ROOT).as_posix())
    # Reaper, real and all other case logic stay AST-identical. Only restore the
    # exact V7 supervisor branch for comparison, not arbitrary changed statements.
    scope = {'linux_kernel.py':'run_namespace','remote.py':'scope_stage',
             'validation_entry.py':'validate_result'}
    unchanged_functions = {}
    for filename, except_name in scope.items():
        a,b = functions(OLD/filename),functions(ROOT/filename)
        assert a.keys() == b.keys()
        for name in a:
            if name == except_name: same_except_v7(a[name],b[name])
            else: assert ast.dump(a[name]) == ast.dump(b[name]), (filename,name)
        unchanged_functions[filename] = list(a)
    a,b = functions(OLD/'contract.py'),functions(ROOT/'contract.py')
    assert set(a)-set(b)=={'check_sigkill_evidence'}
    assert set(b)-set(a)=={'check_abrupt_exit_evidence'}
    for name in set(a)&set(b): assert ast.dump(a[name]) == ast.dump(b[name]),name
    science = {n:h for n,h in before.items() if n.startswith('comparison/')}
    assert all(h==old_manifest['files'][n] for n,h in science.items())
    for name in ('cases.py','protocol.py','prepare_stdin.py','launch_once.py'):
        assert before[name]==old_manifest['files'][name]
    import contract
    assert len(set(contract.UNITS.values()))==10
    assert all('b5d7e99a4bf847059104b981687549d8' in u for u in contract.UNITS.values())
    assert not list(ROOT.glob('USER_*_APPROVAL*'))
    assert not any((ROOT/('execution_'+m+'_attempt1')).exists() for m in ('validation','real'))
    for mode in ('VALIDATION','REAL'):
        row=json.loads((ROOT/('APPROVAL_PENDING_'+mode+'.json')).read_text(encoding='utf-8'))
        assert row['approved'] is False and row['server_execution_approved'] is False
        assert row['production_authorized'] is False and row['manifest_sha256']==sha(ROOT/'FILES.json')
        assert row['comparison_plan_sha256']==sha(ROOT/'comparison/COMPARISON_PLAN.json')
    names = ['tests_revision.AbruptExitTests',
             'tests_revision.V2Tests.test_source_marker_immediately_precedes_abrupt_exit',
             'tests_real.UnifiedEntryTests']
    with (output/'stdout.txt').open('w',encoding='utf-8') as out, (output/'stderr.txt').open('w',encoding='utf-8') as err:
        save=sys.stdout,sys.stderr
        sys.stdout,sys.stderr=out,err
        try:
            result=unittest.TextTestRunner(stream=err,verbosity=2).run(
                unittest.defaultTestLoader.loadTestsFromNames(names))
        finally: sys.stdout,sys.stderr=save
    after={n:sha(ROOT/n) for n in before}
    old_ok=all(sha(OLD/n)==h for n,h in old_manifest['files'].items())
    record={'started_ns':started,'finished_ns':time.time_ns(),'python':sys.version,
            'executable':sys.executable,'preferred_encoding':locale.getpreferredencoding(False),
            'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
            'selected_tests':names,'external_calls':calls,'compiled':compiled,
            'changed_manifest_files':changed,'unchanged_functions_except_exact_v7_block':unchanged_functions,
            'science_unchanged':science,'before_sha256':before,'after_sha256':after,
            'unchanged':before==after,'old_package_unchanged':old_ok,
            'manifest_sha256':sha(ROOT/'FILES.json'),'native_or_mock_kernel_executed':False,
            'SSH_or_SDK_executed':False,'server_execution_approved':False,
            'exit_code':0 if result.wasSuccessful() and before==after and old_ok else 1}
    for name in ('stdout.txt','stderr.txt'):record[name+'_sha256']=sha(output/name)
    dump(output/'RESULT.json',record)
    diff=[]
    for name in changed+['FILES.json','APPROVAL_PENDING_VALIDATION.json','APPROVAL_PENDING_REAL.json']:
        diff.extend(difflib.unified_diff((OLD/name).read_text(encoding='utf-8').splitlines(True),
            (ROOT/name).read_text(encoding='utf-8').splitlines(True),fromfile='v0_4/'+name,tofile='v0_5/'+name))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    print(json.dumps({k:record[k] for k in ('tests','failures','errors','exit_code','unchanged','old_package_unchanged','manifest_sha256')}))
    return record['exit_code']


if __name__=='__main__': raise SystemExit(main())
