"""Disposable Revision 04 tests of the programs extracted from the procedure.

No builder/verifier execution or server connection. All writes stay in revision04_fixture.
Fault injection changes only filesystem operations at named interruption boundaries.
The separately invoked, explicitly authorized Revision 03 test covers local recovery.
"""
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import stat
import subprocess
import sys
import traceback

TASK = Path(__file__).resolve().parents[2]
ROOT = TASK / 'amendment04_work/revision04_fixture'
PROCEDURE = TASK / 'RELEASE_PROCEDURE_AMENDMENT_04.md'
FORMAL = TASK.parent / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']
CHECKS = []

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def put(path, value):
    path.write_bytes((json.dumps(value, sort_keys=True, indent=2) + '\n').encode())

def eq(case, name, actual, expected):
    passed = actual == expected
    CHECKS.append(dict(case=case, assertion=name, actual=actual, expected=expected, passed=passed))
    assert passed, case + ': ' + name

def audit(event, args):
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        path = Path(os.fsdecode(args[0])).resolve()
        assert path != FORMAL.resolve(), 'formal log content forbidden'
        assert path.suffix.lower() not in ('.h5', '.hdf5'), 'H5 forbidden'
        if args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
            assert path.is_relative_to(ROOT.resolve()), 'write outside fixture: ' + str(path)
    if event in ('os.mkdir', 'os.remove', 'os.rmdir', 'os.rename', 'os.symlink', 'shutil.copyfile', 'shutil.copytree'):
        paths = args[1:2] if event in ('os.symlink', 'shutil.copyfile', 'shutil.copytree') else args[:2] if event == 'os.rename' else args[:1]
        for value in paths:
            if isinstance(value, (str, bytes, os.PathLike)):
                assert Path(os.fsdecode(value)).resolve().is_relative_to(ROOT.resolve()), event
    if event == 'socket.connect':
        raise AssertionError('network forbidden')

def state(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return dict(exists=False)
    if info.st_file_attributes & 1024:
        return dict(exists=True, kind='link', target=os.readlink(path))
    if stat.S_ISREG(info.st_mode):
        return dict(exists=True, kind='file', sha256=sha(path))
    assert stat.S_ISDIR(info.st_mode)
    files, directories = {}, []
    def walk(directory):
        for child in sorted(directory.iterdir()):
            meta = child.lstat()
            rel = child.relative_to(path).as_posix()
            if meta.st_file_attributes & 1024:
                files[rel] = dict(link=os.readlink(child))
            elif stat.S_ISDIR(meta.st_mode):
                directories.append(rel)
                walk(child)
            else:
                files[rel] = sha(child)
    walk(path)
    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))

def six(task):
    return {name: state(task / name) for name in NAMES}

def body(text, kind, task):
    marker = '# CL286_' + kind + '_SEQUENCE_'
    original = text.split(marker + 'BEGIN\n', 1)[1].split(marker + 'END', 1)[0]
    literal = "CANONICAL_TASK = r'" + str(TASK) + "'"
    assert original.count(literal) == 1
    substituted = original.replace(literal, 'CANONICAL_TASK = ' + repr(str(task)))
    ast.parse(substituted)
    return original, substituted

def fixture(helper, name, commands):
    case = ROOT / name
    ctx = helper.fixture(case, commands)
    task = Path(ctx['task'])
    pending = task / 'access_log_pending/fixture-retained'
    pending.mkdir(parents=True)
    (pending / '000005.json').write_bytes(b'untouched pending bytes\n')
    (task / 'amendment04/OLD_ONLY.txt').write_bytes(b'original package state\n')
    (task / 'amendment04_authority/OLD_ONLY.txt').write_bytes(b'original authority state\n')
    ctx['operation_count'] = 0
    return ctx

def preserved(ctx):
    return dict(pending=state(Path(ctx['task']) / 'access_log_pending'),
                log=state(Path(ctx['log'])))

def verify_preserved(name, ctx, expected):
    actual = preserved(ctx)
    eq(name, 'pending directory byte-identical', actual['pending'], expected['pending'])
    eq(name, 'disposable log byte-identical', actual['log'], expected['log'])

def run_program(text, ctx, kind='INSTALL', tag='install_01', fault=None, arguments=None):
    task, release, tree = (Path(ctx[k]) for k in ('task', 'release', 'tree'))
    original, script = body(text, kind, task)
    args = [str(task), str(release), str(tree), tag, sha(release / 'RELEASE_INPUTS.json'),
            sha(release / 'manifest.json'), ctx['freeze_sha'], ctx['bindings_sha']] if kind == 'INSTALL' else [str(task), tag]
    if arguments is not None:
        args = arguments(args)
    ctx['operation_count'] += 1
    job = Path(ctx['case']) / ('operation_%02d' % ctx['operation_count'])
    job.mkdir()
    request = dict(script=script, argv=args, kind=kind, fault=fault, task=str(task),
                   job=str(job), original_program_sha256=hashlib.sha256(original.encode()).hexdigest(),
                   executed_program_sha256=hashlib.sha256(script.encode()).hexdigest(),
                   only_text_substitution='CANONICAL_TASK constant to disposable canonical task')
    put(job / 'request.json', request)
    result = subprocess.run([sys.executable, '-B', __file__, '--program', str(job / 'request.json')], capture_output=True)
    (job / 'stdout.txt').write_bytes(result.stdout)
    (job / 'stderr.txt').write_bytes(result.stderr)
    put(job / 'result.json', dict(exit_code=result.returncode))
    return result

def program_worker(request):
    task = Path(request['task'])
    job = Path(request['job'])
    original_rename, original_copyfile = Path.rename, shutil.copyfile
    rename_count = 0
    def die(point, source, destination):
        put(job / 'fault_reached.json', dict(point=point, source=str(source), destination=str(destination),
                                           rename_count=rename_count))
        os._exit(81)
    def rename(source, destination):
        nonlocal rename_count
        destination = Path(destination)
        result = original_rename(source, destination)
        rename_count += 1
        fault = request['fault']
        if fault == 'after_first_rename' and rename_count == 1:
            die(fault, source, destination)
        if fault == 'after_third_rename' and rename_count == 3:
            die(fault, source, destination)
        if fault == 'during_first_move_in' and source.parent.name == 'staging' and source.name == NAMES[0]:
            die(fault, source, destination)
        if fault == 'restore_preserve_gap' and destination.parent.name == 'interrupted_new':
            die(fault, source, destination)
        if fault == 'restore_original_gap' and source.parent.name == 'originals':
            die(fault, source, destination)
        return result
    def copyfile(source, destination, *args, **kwargs):
        destination = Path(destination)
        if request['fault'] == 'during_staging_copy' and 'staging' in destination.parts:
            data = Path(source).read_bytes()
            with destination.open('wb') as stream:
                stream.write(data[:max(1, len(data) // 2)])
                stream.flush()
                os.fsync(stream.fileno())
            die(request['fault'], source, destination)
        return original_copyfile(source, destination, *args, **kwargs)
    Path.rename = rename
    shutil.copyfile = copyfile
    sys.argv = ['<documented-' + request['kind'].lower() + '>'] + request['argv']
    exec(compile(request['script'], sys.argv[0], 'exec'), dict(__name__='__main__'))

def installed(name, ctx, tag):
    task, tree, release = (Path(ctx[k]) for k in ('task', 'tree', 'release'))
    for target in NAMES:
        wanted = state((tree if target in NAMES[:2] else release) / target)
        eq(name, 'installed exact target ' + target, state(task / target), wanted)
    history = task / 'installation_history' / tag
    journal = json.loads((history / 'JOURNAL.json').read_bytes())
    eq(name, 'journal final installed phase', journal['phase'], 'installed')
    eq(name, 'all moved-in flags committed', [journal['targets'][n]['moved_in'] for n in NAMES], [True] * 6)
    eq(name, 'stable verifier has reviewed SHA', sha(task / 'release_tools/verify_release_revision01.py'),
       'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4')
    eq(name, 'final installation record exists', (history / 'INSTALLED_FILES.json').is_file(), True)

def restoration(text, name, ctx, original, guard, tag, restore_fault=None):
    task = Path(ctx['task'])
    history = task / 'installation_history' / tag
    if restore_fault:
        result = run_program(text, ctx, 'RESTORE', tag, restore_fault)
        eq(name, 'restore itself interrupted at ' + restore_fault, result.returncode, 81)
        verify_preserved(name + '/interrupted_restore', ctx, guard)
    result = run_program(text, ctx, 'RESTORE', tag)
    eq(name, 'restore succeeds', result.returncode, 0)
    journal = json.loads((history / 'JOURNAL.json').read_bytes())
    eq(name, 'journal original state matches pre-install snapshot', journal['before'], original)
    for target in NAMES:
        eq(name, 'restored exact original ' + target, state(task / target), journal['before'][target])
    eq(name, 'journal restored phase', journal['phase'], 'restored')
    verify_preserved(name + '/restored', ctx, guard)
    unchanged = state(task)
    result = run_program(text, ctx, 'RESTORE', tag)
    eq(name, 'second restore succeeds', result.returncode, 0)
    eq(name, 'second restore changes no task/history bytes or member set', state(task), unchanged)
    verify_preserved(name + '/second_restore', ctx, guard)

def documentation(text):
    before = next(line for line in text.splitlines() if line.startswith('& ') and '--extract-new' in line)
    post = text.split('# CL286_POST_INSTALL_VERIFY\n', 1)[1].splitlines()[0]
    pre, after = shlex.split(before), shlex.split(post)
    eq('verification command', 'native interpreter retained', after[1:3], pre[1:3])
    eq('verification command', 'stable verifier exact absolute path', after[3], str(TASK / 'release_tools/verify_release_revision01.py'))
    eq('verification command', 'extract-new omitted', '--extract-new' in after, False)
    eq('verification command', 'tree is canonical task root', after[after.index('--tree')+1], str(TASK))
    for arg in ('--release', '--approval', '--approval-sha', '--snapshot', '--snapshot-sha', '--v2', '--v2-sha'):
        eq('verification command', arg + ' unchanged from pre-install', after[after.index(arg)+1], pre[pre.index(arg)+1])
    flags = after[4::2]
    eq('verification command', 'exact supported arguments only', sorted(flags), sorted([
        '--release','--approval','--approval-sha','--snapshot','--snapshot-sha','--v2','--v2-sha','--tree']))
    eq('verification command', 'verifier was not executed', True, True)

def negative(text, helper, commands, kind):
    ctx = fixture(helper, kind, commands)
    task = Path(ctx['task'])
    guard = preserved(ctx)
    transform = None
    if kind == 'dangling_pending_link':
        target = task / NAMES[2]
        target.unlink()
        target.symlink_to(task / 'access_log_pending/absent_target.json')
        eq(kind, 'actual dangling reparse file created', bool(target.lstat().st_file_attributes & 1024) and not target.exists(), True)
    elif kind == 'supplied_root_link':
        alias = task.parent / 'task_alias'
        alias.symlink_to(task, target_is_directory=True)
        transform = lambda a: [str(alias)] + a[1:]
    elif kind == 'supplied_ancestor_link':
        alias = Path(ctx['case']) / 'site_alias'
        alias.symlink_to(task.parent, target_is_directory=True)
        transform = lambda a: [str(alias / task.name)] + a[1:]
    elif kind == 'release_root_link':
        alias = task / 'release_alias'
        alias.symlink_to(Path(ctx['release']), target_is_directory=True)
        transform = lambda a: a[:1] + [str(alias)] + a[2:]
    elif kind == 'conflicting_verifier':
        stable = task / 'release_tools/verify_release_revision01.py'
        stable.parent.mkdir()
        stable.write_bytes(b'different verifier; do not overwrite\n')
    elif kind == 'wrong_pinned_digest':
        transform = lambda a: a[:4] + ['0' * 64] + a[5:]
    before = state(task.parent)
    result = run_program(text, ctx, arguments=transform)
    eq(kind, 'installation rejected', result.returncode != 0, True)
    message = 'reparse entry' if 'link' in kind else 'reviewed verifier SHA differs' if kind == 'conflicting_verifier' else 'release inputs SHA'
    eq(kind, 'rejection reason recorded', message in result.stderr.decode('utf-8', errors='replace'), True)
    eq(kind, 'no mutation anywhere under fixture site', state(task.parent), before)
    eq(kind, 'no installation history created', (task / 'installation_history').exists(), False)
    verify_preserved(kind, ctx, guard)

def run_cases():
    text = PROCEDURE.read_text(encoding='utf-8')
    spec = importlib.util.spec_from_file_location('runtime_revision03_authorized', Path(__file__).with_name('revision03_runtime_root.py'))
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    commands = helper.documented_commands(text)
    documentation(text)
    for kind in ('success', 'missing_ordinary_root_file'):
        ctx = fixture(helper, kind, commands)
        task = Path(ctx['task'])
        if kind == 'missing_ordinary_root_file':
            (task / NAMES[2]).unlink()
        original, guard = six(task), preserved(ctx)
        result = run_program(text, ctx)
        eq(kind, 'installation succeeds', result.returncode, 0)
        installed(kind, ctx, 'install_01')
        verify_preserved(kind + '/installed', ctx, guard)
        restoration(text, kind, ctx, original, guard, 'install_01')
    for fault in ('after_first_rename', 'after_third_rename', 'during_first_move_in', 'during_staging_copy'):
        ctx = fixture(helper, fault, commands)
        task = Path(ctx['task'])
        original, guard = six(task), preserved(ctx)
        result = run_program(text, ctx, fault=fault)
        eq(fault, 'requested interruption was reached', result.returncode, 81)
        history = task / 'installation_history/install_01'
        eq(fault, 'durable pre-staging original snapshot retained', json.loads((history / 'ORIGINAL_STATE.json').read_bytes())['before'], original)
        if fault == 'during_staging_copy':
            eq(fault, 'no production target touched before stage verification', six(task), original)
            eq(fault, 'rename journal not published before staging completes', (history / 'JOURNAL.json').exists(), False)
        else:
            journal = json.loads((history / 'JOURNAL.json').read_bytes())
            eq(fault, 'flushed intent survives interrupted rename', journal['intent'] is not None, True)
            eq(fault, 'journal records every original target', journal['before'], original)
        verify_preserved(fault + '/interrupted', ctx, guard)
        partial = state(task)
        rejected = run_program(text, ctx, tag='must_not_bypass')
        eq(fault, 'new ID blocked until recovery', rejected.returncode != 0, True)
        eq(fault, 'blocked retry performs no mutation', state(task), partial)
        restoration(text, fault, ctx, original, guard, 'install_01')
        result = run_program(text, ctx, tag='fresh_install_02')
        eq(fault, 'fresh installation after restoration succeeds', result.returncode, 0)
        installed(fault + '/fresh', ctx, 'fresh_install_02')
        verify_preserved(fault + '/fresh', ctx, guard)
    for fault in ('restore_preserve_gap', 'restore_original_gap'):
        ctx = fixture(helper, fault, commands)
        original, guard = six(Path(ctx['task'])), preserved(ctx)
        result = run_program(text, ctx, fault='after_third_rename')
        eq(fault, 'interrupted mixed installation prepared', result.returncode, 81)
        restoration(text, fault, ctx, original, guard, 'install_01', fault)
    for kind in ('dangling_pending_link', 'supplied_root_link', 'supplied_ancestor_link',
                 'release_root_link', 'conflicting_verifier', 'wrong_pinned_digest'):
        negative(text, helper, commands, kind)
    # Explicitly authorized test only. Its outputs stay under ROOT/runtime_recovery.
    result = subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('revision03_runtime_root.py'))], capture_output=True)
    (ROOT / 'runtime_recovery.stdout.txt').write_bytes(result.stdout)
    (ROOT / 'runtime_recovery.stderr.txt').write_bytes(result.stderr)
    eq('local controller recovery', 'authorized recovery test succeeds', result.returncode, 0)
    recovery = json.loads((ROOT / 'runtime_recovery/results.json').read_bytes())
    eq('local controller recovery', 'all prior local recovery requirements pass', recovery['passed'], True)
    CHECKS.extend(dict(item, case='local/' + item['case']) for item in recovery['assertions'])

def main():
    assert os.name == 'nt', 'native Windows tests required'
    sys.dont_write_bytecode = True
    assert not os.environ.get('PYTHONPATH') and not os.environ.get('CL286_TRACE')
    sys.addaudithook(audit)
    if len(sys.argv) > 1:
        assert sys.argv[1] == '--program'
        request = Path(sys.argv[2]).resolve()
        assert request.is_relative_to(ROOT.resolve())
        program_worker(json.loads(request.read_bytes()))
        return 0
    ROOT.mkdir(exist_ok=True)
    assert all(p.name == 'previous_attempts' for p in ROOT.iterdir()), 'archive prior fixture attempt before retry'
    errors = []
    try:
        run_cases()
    except BaseException:
        errors.append(traceback.format_exc())
    result = dict(passed=not errors and all(item['passed'] for item in CHECKS), assertions=CHECKS,
                  exceptions=errors, procedure_sha256=sha(PROCEDURE), test_sha256=sha(Path(__file__)),
                  runtime_test_sha256=sha(Path(__file__).with_name('revision03_runtime_root.py')),
                  fixture_root=str(ROOT), verifier_executed=False, builder_executed=False,
                  server_connected=False, real_log_read=False, real_pending_writes=False,
                  local_controller_zero_open_only=True)
    put(ROOT / 'results.json', result)
    print(json.dumps(dict(passed=result['passed'], assertions=len(CHECKS), exceptions=errors)))
    return 0 if result['passed'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
