# -*- coding: utf-8 -*-
"""The only Revision 03 test: native recovery across the documented installation.

All created files are below revision04_fixture/runtime_recovery. No inherited test,
builder, verifier, truth stage, server or real access log is executed/read here.
The documented installation body and reconnect argv are extracted from the procedure.
The reconnect worker replaces Access.acquire with a failing tripwire and supplies
synthetic external subprocess responses, including remote refusal of reopening.
Zero opens covers the LOCAL controller only, not the remote no-reopen decision.
Controller main, argument parsing, native lock, pending publication/recovery and
ack logic run from the exact installed production source bytes.
"""
import ast
import base64
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import shutil
import subprocess
import sys
import traceback

TASK = Path(__file__).resolve().parents[2]
SOURCE = TASK / 'amendment04'
ROOT = TASK / 'amendment04_work/revision04_fixture/runtime_recovery'
PROCEDURE = TASK / 'RELEASE_PROCEDURE_AMENDMENT_04.md'
FORMAL = TASK.parent / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
PRODUCTION_CONTROLLER = str(SOURCE / 'cl286_controller.py')
STAMP = '2026-01-02T03:04:05+08:00'  # deliberately distinct synthetic original time
CHECKS = []


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def put(path, value):
    Path(path).write_bytes(encoded(value))


def eq(case, name, actual, expected):
    ok = actual == expected
    CHECKS.append(dict(case=case, assertion=name, actual=actual, expected=expected, passed=ok))
    assert ok, name


def audit(event, args):
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        path = Path(os.fsdecode(args[0])).resolve()
        if path == FORMAL.resolve():
            raise AssertionError('formal log access forbidden in this test')
        if path.suffix.lower() in ('.h5', '.hdf5'):
            raise AssertionError('H5 access forbidden')
        if args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
            assert path.is_relative_to(ROOT.resolve()), 'write outside disposable root: ' + str(path)
    if event in ('os.mkdir', 'os.remove', 'os.rmdir', 'os.rename', 'shutil.copyfile', 'shutil.copytree'):
        paths = args[1:2] if event in ('shutil.copyfile', 'shutil.copytree') else args[:2] if event == 'os.rename' else args[:1]
        for value in paths:
            if isinstance(value, (str, bytes, os.PathLike)):
                assert Path(os.fsdecode(value)).resolve().is_relative_to(ROOT.resolve()), event


def controller(path):
    for name in ('cl286_controller', 'cl286_runtime', 'cl286_preflight'):
        sys.modules.pop(name, None)
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location('cl286_controller', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    assert module.pending_directory(path.parent.parent.parent / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').is_relative_to(ROOT.resolve())
    return module


def documented_commands(text):
    commands = {}
    for mode in ('PREFLIGHT', 'TRUTH', 'ATTACH', 'CONTINUE'):
        line = text.split('# CL286_MODE_' + mode + '\n', 1)[1].splitlines()[0]
        words = shlex.split(line, posix=True)
        assert words.pop(0) == '&'
        commands[mode.lower()] = words
    return commands


def command_for(ctx, mode, alternate=False):
    words = list(ctx['commands'][mode])
    replacements = {
        ctx['commands'][mode][0]: sys.executable,
        PRODUCTION_CONTROLLER: str(Path(ctx['alternate'] if alternate else ctx['task']) / 'amendment04/cl286_controller.py'),
        'FREEZE_SHA_FROM_DISPATCH': ctx['freeze_sha'],
        'BINDINGS_V3_SHA_FROM_DISPATCH': ctx['bindings_sha'],
        'RUN_ID_FROM_DISPATCH': 'truth_run_01',
        '/home/thsxw/cl131/cl286_noise_controls_execution/BINDINGS_CL286_TRUTH_v3.json': ctx['remote_binding'],
    }
    return [replacements.get(word, word) for word in words]


def tear(ctx):
    code = controller(Path(ctx['task']) / 'amendment04/cl286_controller.py')
    code.now = lambda: STAMP
    original = os.fdopen

    class TornWriter:
        def __init__(self, stream):
            self.stream = stream
        def __getattr__(self, name):
            return getattr(self.stream, name)
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return self.stream.__exit__(*args)
        def write(self, body):
            # This is the real append's first log write, after pending fsync/publication.
            cut = body.index('第'.encode()) + 1
            self.stream.write(body[:cut])
            self.stream.flush()
            os.fsync(self.stream.fileno())
            os._exit(79)

    os.fdopen = lambda *a, **k: TornWriter(original(*a, **k))
    code.append_receipt(Path(ctx['log']), ctx['receipt'], idempotent=True)
    raise AssertionError('native append fault was not reached')


def reconnect(ctx, mode, alternate):
    command = command_for(ctx, mode, alternate)
    installed = Path(command[2])
    assert installed.resolve().is_relative_to(ROOT.resolve())
    assert (installed.parent.parent.parent / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').resolve() == Path(ctx['log']).resolve()
    sys.path.insert(0, str(installed.parent))
    import cl286_runtime as runtime
    calls, opens = [], []
    state = dict(ack=None)
    identity = dict(run_id='truth_run_01', mode='truth', freeze_sha256=ctx['freeze_sha'], bindings_sha256=ctx['bindings_sha'])
    envelope = dict(identity, sequence=1, role='A1', payload=ctx['receipt'],
                    payload_sha256=hashlib.sha256(encoded(ctx['receipt'])).hexdigest())

    def forbid_open(*args, **kwargs):
        opens.append('unexpected Access.acquire')
        raise AssertionError('no new role may open')
    runtime.Access.acquire = forbid_open

    def external(argv, **kwargs):
        assert argv[0] == sys.executable and '-T' in argv, 'non-fixture external command'
        if argv[-1] == 'nvidia-smi':
            calls.append('nvidia-smi')
            return subprocess.CompletedProcess(argv, 0, b'local metadata fixture; no server\n', b'')
        words = shlex.split(argv[-1])
        if '--transport-op' in words:
            operation = words[words.index('--transport-op') + 1]
            request = json.loads(base64.b64decode(words[words.index('--request-json') + 1]))
            assert all(request[k] == value for k, value in identity.items())
            calls.append(operation)
            if operation == 'launch':
                assert request['continue'] and state['ack'] is not None
                return subprocess.CompletedProcess(argv, 1, b'', b'fixture remote refuses retained uncertain A1; no reopen\n')
            if operation == 'ack':
                state['ack'] = request['ack']
                result = dict(identity, ack=state['ack'], sha256=hashlib.sha256(encoded(state['ack'])).hexdigest())
            else:
                assert operation in ('poll', 'reconcile')
                result = dict(identity, state='exited', launch=dict(identity, request='old-metadata-request'),
                              heartbeat=None, terminal=dict(status='failed', rc=1), reports=[],
                              receipts=[dict(stem='001_A1', receipt=envelope, ack=state['ack'])])
            return subprocess.CompletedProcess(argv, 0, ('CL286_RPC ' + json.dumps(result) + '\n').encode(), b'')
        assert '-c' in words, 'unexpected external request'
        calls.append('fetch')
        return subprocess.CompletedProcess(argv, 0, b'CL286_FILES []\n', b'')

    def no_subprocess(*args, **kwargs):
        raise AssertionError('actual child process/server invocation forbidden in reconnect worker')
    subprocess.run = external
    subprocess.Popen = no_subprocess
    sys.argv = command[2:]
    error = None
    try:
        runpy.run_path(str(installed), run_name='__main__')
    except SystemExit as exc:
        rc = int(exc.code or 0)
    except Exception as exc:
        rc = 1
        error = dict(type=type(exc).__name__, text=str(exc), traceback=traceback.format_exc())
    else:
        rc = 0
    put(Path(ctx['case']) / (mode + ('.alternate' if alternate else '.installed') + '.json'),
        dict(documented_command=command, controller_sys_argv=sys.argv, exit_code=rc,
             error=error, external_metadata_calls=calls, acknowledgement=state['ack'],
             additional_role_opens=len(opens), actual_subprocesses=0,
             note='Local controller coverage only: Access.acquire is a failing tripwire; external subprocess responses and remote no-reopen refusal are supplied by the fixture.'))
    return 0


def fixture(case, commands):
    case.mkdir()
    site = case / 's'
    task = site / 't'
    task.mkdir(parents=True)
    release = task / 'amendment04_release_reviewed_01'
    tree = task / 'amendment04_release_verify_01'
    release.mkdir(); tree.mkdir()
    package = tree / 'amendment04'; package.mkdir()
    # Source bytes only; never import any existing test or read scientific inputs.
    for p in SOURCE.rglob('*'):
        relative = p.relative_to(SOURCE)
        if p.is_file() and relative.parts[0] not in ('tests', '__pycache__') and p.name != 'manifest.json' and p.suffix != '.pyc':
            target = package / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, target)
    shutil.copytree(TASK / 'amendment04_authority', tree / 'amendment04_authority')
    config = json.loads((package / 'config.json').read_bytes())
    config['desktop'] = dict(python=sys.executable, ssh=sys.executable, target='synthetic-no-server', free_bytes=0)
    config['launch'] = dict(python=sys.executable, work=str(case / 'remote_metadata_only'))
    put(package / 'config.json', config)
    manifest = {p.relative_to(package).as_posix(): sha(p) for p in package.rglob('*') if p.is_file()}
    put(package / 'manifest.json', manifest)
    shutil.copyfile(package / 'manifest.json', release / 'manifest.json')
    # These are unsigned disposable metadata placeholders, not builder output or a release.
    (release / 'amendment04_deploy.tar').write_bytes(b'SYNTHETIC METADATA PLACEHOLDER; not a tar; never extracted\n')
    identity = dict(manifest_sha256=sha(release / 'manifest.json'),
                    package_sha256=sha(release / 'amendment04_deploy.tar'), synthetic_fixture=True)
    (release / 'CODE_FREEZE_CL286_AMENDMENT_04.md').write_bytes(
        ('# Unsigned synthetic fixture metadata\n\n```json\n' + json.dumps(identity) + '\n```\n').encode())
    put(release / 'BINDINGS_CL286_TRUTH_v3.json', dict(synthetic=True, freeze_sha256=sha(release / 'CODE_FREEZE_CL286_AMENDMENT_04.md'), files={}))
    members = {p.relative_to(tree).as_posix(): sha(p) for p in tree.rglob('*') if p.is_file()}
    put(release / 'RELEASE_INPUTS.json', dict(members=members, freeze_identity=identity, synthetic_fixture=True))
    for name in ('amendment04', 'amendment04_authority'):
        shutil.copytree(tree / name, task / name)
    (task / 'amendment04/tests').mkdir()
    (task / 'amendment04/tests/PRESERVE.txt').write_bytes(b'old tests preserved by package backup\n')
    shutil.copyfile(SOURCE / 'tests/verify_release_revision01.py', task / 'amendment04/tests/verify_release_revision01.py')
    for name in ('CODE_FREEZE_CL286_AMENDMENT_04.md', 'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json'):
        shutil.copyfile(release / name, task / name)
    (task / 'REPORT_CL286.md').write_bytes(b'local metadata fixture report\n')
    (task / 'truth_run_01').mkdir()
    (task / 'truth_run_01/PRESERVE.txt').write_bytes(b'retained desktop run evidence\n')
    log = site / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
    log.parent.mkdir(); log.write_bytes('## 第 4 条（一次性元数据日志）\n'.encode())
    freeze_sha = sha(release / 'CODE_FREEZE_CL286_AMENDMENT_04.md')
    bindings_sha = sha(release / 'BINDINGS_CL286_TRUTH_v3.json')
    receipt = dict(role='A1', seed='synthetic', freeze_sha256=freeze_sha, source_sha256=bindings_sha,
                   status='stopped', opens=None, closes=None, gets=None, planned_windows=0,
                   access_uncertain=True, read_state='可能已打开，次数不明', products={})
    ctx = dict(case=str(case), task=str(task), release=str(release), tree=str(tree), log=str(log),
               alternate=str(site / 'different_root'), commands=commands,
               freeze_sha=freeze_sha, bindings_sha=bindings_sha,
               remote_binding=config['launch']['work'] + '/BINDINGS_CL286_TRUTH_v3.json', receipt=receipt)
    put(case / 'context.json', ctx)
    return ctx


def scenario(mode, commands, install_body):
    case = ROOT / mode
    ctx = fixture(case, commands)
    task, release, tree, log = (Path(ctx[k]) for k in ('task', 'release', 'tree', 'log'))
    code = controller(task / 'amendment04/cl286_controller.py')
    prefix = log.read_bytes()
    pending = code.pending_directory(log)
    expected_key = hashlib.sha256(os.path.normcase(str(log.resolve())).encode()).hexdigest()[:16]
    eq(mode, 'canonical pending location uses the disposable installed task', str(pending), str(task / 'access_log_pending' / expected_key))
    result = subprocess.run([sys.executable, '-B', __file__, '--tear', str(case / 'context.json')], capture_output=True)
    eq(mode, 'real native append process dies after pending publication', result.returncode, 79)
    pending_record = pending / '000005.json'
    transaction = json.loads(pending_record.read_bytes())
    entry = base64.b64decode(transaction['entry_base64'])
    torn = log.read_bytes()
    eq(mode, 'pending entry digest matches original bytes', hashlib.sha256(entry).hexdigest(), transaction['entry_sha256'])
    eq(mode, 'log actually torn inside UTF8 after durable pending', torn, prefix + entry[:entry.index('第'.encode()) + 1])
    pending_before = {p.name: sha(p) for p in pending.iterdir() if p.is_file()}
    report_before, run_before = sha(task / 'REPORT_CL286.md'), sha(task / 'truth_run_01/PRESERVE.txt')
    install_args = [str(task), str(release), str(tree), 'synthetic_install', sha(release / 'RELEASE_INPUTS.json'),
                    sha(release / 'manifest.json'), ctx['freeze_sha'], ctx['bindings_sha']]
    production_literal = "CANONICAL_TASK = r'" + str(TASK) + "'"
    assert install_body.count(production_literal) == 1
    install_body = install_body.replace(production_literal, 'CANONICAL_TASK = ' + repr(str(task)))
    result = subprocess.run([sys.executable, '-B', '-'] + install_args, input=install_body.encode(), capture_output=True)
    (case / 'installation.stdout.txt').write_bytes(result.stdout)
    (case / 'installation.stderr.txt').write_bytes(result.stderr)
    put(case / 'installation_command.json', dict(argv=[sys.executable, '-B', '-'] + install_args,
                                                script_sha256=hashlib.sha256(install_body.encode()).hexdigest()))
    eq(mode, 'exact documented installation body succeeds', result.returncode, 0)
    eq(mode, 'installed production controller bytes remain exact', sha(task / 'amendment04/cl286_controller.py'), sha(SOURCE / 'cl286_controller.py'))
    for name in ('manifest.json',):
        eq(mode, name + ' installed from reviewed release', sha(task / 'amendment04' / name), sha(release / name))
    for name in ('CODE_FREEZE_CL286_AMENDMENT_04.md', 'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json'):
        eq(mode, name + ' installed bytes verified', sha(task / name), sha(release / name))
    history = task / 'installation_history/synthetic_install/originals'
    eq(mode, 'old package including tests preserved', (history / 'amendment04/tests/PRESERVE.txt').read_bytes(), b'old tests preserved by package backup\n')
    eq(mode, 'pre-existing desktop run evidence preserved', sha(task / 'truth_run_01/PRESERVE.txt'), run_before)
    eq(mode, 'pre-existing report preserved', sha(task / 'REPORT_CL286.md'), report_before)
    eq(mode, 'pending directory unchanged across package installation', str(code.pending_directory(log)), str(pending))
    eq(mode, 'all pending bytes unchanged by installation', {p.name: sha(p) for p in pending.iterdir() if p.is_file()}, pending_before)
    eq(mode, 'installation did not repair or modify torn log', log.read_bytes(), torn)
    # A fully populated sibling task copy derives the SAME disposable log and a DIFFERENT
    # pending store. Test the observed failure, without claiming a universal code-level guard.
    alternate = Path(ctx['alternate']); alternate.mkdir()
    shutil.copytree(task / 'amendment04', alternate / 'amendment04')
    for name in ('CODE_FREEZE_CL286_AMENDMENT_04.md', 'BINDINGS_CL286_TRUTH_v3.json'):
        shutil.copyfile(task / name, alternate / name)
    eq(mode, 'different root derives the same physical disposable log',
       str((alternate.parent / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').resolve()), str(log.resolve()))
    result = subprocess.run([sys.executable, '-B', __file__, '--worker', str(case / 'context.json'), mode, 'alternate'], capture_output=True)
    eq(mode, 'alternate controller harness completes observation', result.returncode, 0)
    bad = json.loads((case / (mode + '.alternate.json')).read_bytes())
    eq(mode, 'different root fails before append on torn UTF8', bad['error']['type'], 'UnicodeDecodeError')
    eq(mode, 'different root leaves exact torn bytes unchanged', log.read_bytes(), torn)
    eq(mode, 'different root makes no transport request', bad['external_metadata_calls'], [])
    eq(mode, 'different root creates no pending directory', (alternate / 'access_log_pending').exists(), False)
    eq(mode, 'different root opens no additional role', bad['additional_role_opens'], 0)
    result = subprocess.run([sys.executable, '-B', __file__, '--worker', str(case / 'context.json'), mode, 'installed'], capture_output=True)
    (case / 'reconnect.stdout.txt').write_bytes(result.stdout)
    (case / 'reconnect.stderr.txt').write_bytes(result.stderr)
    eq(mode, 'documented reconnect harness completes', result.returncode, 0)
    good = json.loads((case / (mode + '.installed.json')).read_bytes())
    eq(mode, 'actual installed main received documented argv', good['controller_sys_argv'], command_for(ctx, mode)[2:])
    eq(mode, 'reconnect retains stopped-run outcome', good['exit_code'], 1)
    eq(mode, 'exact missing suffix repaired', log.read_bytes(), prefix + entry)
    eq(mode, 'already written torn prefix retained', log.read_bytes()[:len(torn)], torn)
    eq(mode, 'original entry number retained', code.last_number(log.read_bytes()), transaction['number'])
    ack = good['acknowledgement']['acknowledgement']
    eq(mode, 'original acknowledged number retained', ack['number'], 5)
    eq(mode, 'original acknowledged time retained', ack['local_time'], STAMP)
    key = ('\nCL286-amendment04/' + ctx['freeze_sha'] + '/A1\n').encode()
    eq(mode, 'exactly one authoritative A1 entry', log.read_bytes().count(key), 1)
    eq(mode, 'pending transaction still exact after reconnect', {p.name: sha(p) for p in pending.iterdir() if p.is_file()}, pending_before)
    eq(mode, 'reconnect opens no additional role', good['additional_role_opens'], 0)
    eq(mode, 'reconnect makes no actual external subprocess', good['actual_subprocesses'], 0)
    if mode == 'attach':
        eq(mode, 'attach never requests a launch', 'launch' in good['external_metadata_calls'], False)
    else:
        eq(mode, 'continue confirms ack before refused launch', good['external_metadata_calls'].index('ack') < good['external_metadata_calls'].index('launch'), True)
        eq(mode, 'continue refusal identifies retained uncertain role', 'retained uncertain A1' in good['error']['text'], True)


def main():
    assert os.name == 'nt', 'this test requires the native Windows journal writer'
    sys.dont_write_bytecode = True
    for key in ('PYTHONPATH', 'CL286_TRACE'):
        assert not os.environ.get(key), 'unexpected test environment: ' + key
    sys.addaudithook(audit)
    if len(sys.argv) > 1:
        operation = sys.argv[1]
        context = Path(sys.argv[2]).resolve()
        assert context.is_relative_to(ROOT.resolve())
        ctx = json.loads(context.read_bytes())
        if operation == '--tear':
            tear(ctx)
        assert operation == '--worker'
        return reconnect(ctx, sys.argv[3], sys.argv[4] == 'alternate')
    ROOT.mkdir(exist_ok=False)
    errors = []
    try:
        text = PROCEDURE.read_text(encoding='utf-8')
        commands = documented_commands(text)
        install_body = text.split('# CL286_INSTALL_SEQUENCE_BEGIN\n', 1)[1].split('# CL286_INSTALL_SEQUENCE_END', 1)[0]
        ast.parse(install_body)
        for mode, command in commands.items():
            eq('documented modes', mode + ' fixed absolute controller', command[2], PRODUCTION_CONTROLLER)
            eq('documented modes', mode + ' fixed native interpreter', command[0], sys.executable)
        for mode in ('attach', 'continue'):
            scenario(mode, commands, install_body)
    except BaseException:
        errors.append(traceback.format_exc())
    result = dict(passed=not errors and all(r['passed'] for r in CHECKS), assertions=CHECKS, exceptions=errors,
                  procedure_sha256=sha(PROCEDURE), test_sha256=sha(Path(__file__)),
                  production_source_sha256={n: sha(SOURCE / n) for n in ('cl286_controller.py', 'cl286_runtime.py', 'cl286_preflight.py')},
                  fixture_root=str(ROOT), real_log_read=False, real_pending_writes=False,
                  inherited_tests_run=False, release_builder_or_verifier_run=False)
    # Bytes are represented as digests for compact, exact evidence; equality was on raw bytes.
    def serial(value):
        if isinstance(value, bytes):
            return dict(bytes=len(value), sha256=hashlib.sha256(value).hexdigest())
        raise TypeError(type(value))
    (ROOT / 'results.json').write_bytes((json.dumps(result, ensure_ascii=False, indent=2, default=serial) + '\n').encode())
    print(json.dumps(dict(passed=result['passed'],assertions=len(CHECKS),exceptions=errors), ensure_ascii=False))
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
