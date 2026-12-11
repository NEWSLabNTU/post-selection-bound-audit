"""CL v0.90 P1 second fix: local tests of run_c2r_0001_readonly_fix2.py (Windows, the runner's own platform), every case of
test_run_c2r_0001_readonly_fix1.py plus the new ones.  No network: ssh, the connection listing and `which` are injected;
evidence roots are temporary directories under TEMP, which the fix run points inside cl90_c2r_0001_readonly_check.
python -B tests/test_run_c2r_0001_readonly_fix2.py <out-json>"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import run_c2r_0001_readonly_fix2 as R  # noqa: E402

SHA = hashlib.sha256(R.REMOTE_SCRIPT.read_bytes()).hexdigest()
OK_SCAN = {'vpn': [{'Name': 'NEWSLAB442', 'ConnectionStatus': 'Connected'}], 'vpn_all_user': [],
           'find_route': [{'InterfaceAlias': 'NEWSLAB442', 'IPAddress': '192.168.42.1'}], 'exact_name': [],
           'pattern_match': [], 'tcp_to_server': [], 'python': [], 'process_total': 1}
WHICH_OK = lambda name: R.SSH_EXE
CHECKS = []


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': detail})


class FakeSSH:
    def __init__(self, rc=0, out=None, err=b'', raise_timeout=False):
        self.rc, self.err, self.raise_timeout = rc, err, raise_timeout
        self.out = out if out is not None else b'{"section": "nvidia_smi"}\n{"section": "done"}\n'
        self.calls = []

    def __call__(self, argv, input=None, capture_output=None, timeout=None):
        self.calls.append({'argv': argv, 'input_sha': hashlib.sha256(input).hexdigest(), 'timeout': timeout})
        if self.raise_timeout:
            raise subprocess.TimeoutExpired(argv, timeout, output=b'{"section": "nvidia_smi"}\n', stderr=b'')
        return subprocess.CompletedProcess(argv, self.rc, self.out, self.err)


TEMP_ROOTS = []


def ev():
    TEMP_ROOTS.append(Path(tempfile.mkdtemp(prefix='cl90_runner_test_')))
    return TEMP_ROOTS[-1]


def attempts(root):
    return sorted(p.name for p in (root / 'check').glob('attempt_*')) if (root / 'check').is_dir() else []


def main(argv):
    A = R.APPROVAL_LINE
    real_check = R.HERE / 'evidence' / 'check'
    real_before = real_check.exists()
    check('the real evidence/check does not exist before the tests (no SSH attempt registered)', not real_before, str(real_check))
    # 2: approval line
    e = ev()
    rc = R.run(['x', '批准 CL v0.87：只读取证'], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('the old CL v0.87 approval line -> exit 2', rc == 2 and not attempts(e), rc)
    rc = R.run(['x', A, '--confirmed'], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('--confirmed without text -> exit 2', rc == 2 and not attempts(e), rc)
    # 3: stdin SHA must be the reviewed one
    rc = R.run(['x', A, '--confirmed', 'ok'], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha='0' * 64)
    check('stdin SHA differs from the reviewed SHA -> exit 3, no attempt', rc == 3 and not attempts(e), rc)
    # 5: listing, no confirmation
    rc = R.run(['x', A], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    scans = sorted((e / 'local_scan').glob('scan_*.json'))
    check('no confirmation -> listing saved, exit 5, no attempt dir', rc == 5 and not attempts(e) and len(scans) == 1, rc)
    # 5: confirmed but the listing contradicts it
    for label, scan, which in (
            ('VPN disconnected', dict(OK_SCAN, vpn=[{'Name': 'NEWSLAB442', 'ConnectionStatus': 'Disconnected'}]), WHICH_OK),
            ('ssh.exe running', dict(OK_SCAN, exact_name=[{'ProcessId': 7, 'Name': 'ssh.exe'}]), WHICH_OK),
            ('process naming the server', dict(OK_SCAN, pattern_match=[{'ProcessId': 8, 'Name': 'x.exe',
                                                                       'CommandLine': 'x thsxw@10.4.42.243'}]), WHICH_OK),
            ('TCP to server', dict(OK_SCAN, tcp_to_server=[{'RemoteAddress': '10.4.42.243', 'RemotePort': 22}]), WHICH_OK),
            ('ssh resolves to Git ssh', OK_SCAN, lambda n: r'C:\Program Files\Git\usr\bin\ssh.exe')):
        fake = FakeSSH()
        rc = R.run(['x', A, '--confirmed', '确认'], ev_root=e, ssh=fake, scanner=lambda scan=scan: scan, which=which,
                   expected_sha=SHA)
        check('confirmed but %s -> exit 5, no attempt, no ssh' % label, rc == 5 and not attempts(e) and not fake.calls, rc)
    # 0: one attempt
    fake = FakeSSH()
    rc = R.run(['x', A, '--confirmed', '确认 (a)(b)'], ev_root=e, ssh=fake, scanner=lambda: OK_SCAN, which=WHICH_OK,
               expected_sha=SHA)
    adir = e / 'check' / 'attempt_01'
    files = sorted(p.name for p in adir.iterdir()) if adir.is_dir() else []
    payload = json.loads((adir / 'PAYLOAD.json').read_text(encoding='utf-8')) if adir.is_dir() else {}
    exit_rec = json.loads((adir / 'SSH_EXIT.json').read_text(encoding='utf-8')) if adir.is_dir() else {}
    check('success -> exit 0, exactly attempt_01 with the six files',
          rc == 0 and attempts(e) == ['attempt_01'] and files == ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json',
                                                                   'stderr.txt', 'stdin.sha256', 'stdout.jsonl'], files)
    check('one ssh call with the inherited argv, script on stdin, timeout 900',
          len(fake.calls) == 1 and fake.calls[0]['argv'] == R.SSH + [R.REMOTE] and fake.calls[0]['input_sha'] == SHA
          and fake.calls[0]['timeout'] == 900, fake.calls)
    check('PAYLOAD binds stdin SHA, confirmation verbatim and the step-2 results',
          payload.get('stdin_sha256') == SHA and payload.get('confirmation_verbatim') == '确认 (a)(b)'
          and (adir / 'stdin.sha256').read_text(encoding='ascii').strip() == SHA
          and not payload['step2']['bindings']['problems'] and not payload['step2']['token_scan']['problems']
          and not payload['step2']['identity']['problems'], None)
    check('SSH_EXIT: done row, order, existing evidence unchanged', exit_rec.get('last_row_is_done')
          and exit_rec.get('sections_in_order') == ['nvidia_smi', 'done'] and exit_rec.get('old_evidence_unchanged'), exit_rec.get('rows'))
    # 4: never a second attempt
    fake2 = FakeSSH()
    rc = R.run(['x', A, '--confirmed', '确认'], ev_root=e, ssh=fake2, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('existing attempt -> exit 4, no ssh, attempt untouched', rc == 4 and not fake2.calls and attempts(e) == ['attempt_01'], rc)
    # failures after registration: reported, attempt kept, exit 1
    e2 = ev()
    rc = R.run(['x', A, '--confirmed', '确认'], ev_root=e2, ssh=FakeSSH(rc=255, out=b''), scanner=lambda: OK_SCAN,
               which=WHICH_OK, expected_sha=SHA)
    rec = json.loads((e2 / 'check/attempt_01/SSH_EXIT.json').read_text(encoding='utf-8'))
    check('exit 255 without output -> exit 1, note_255, attempt kept', rc == 1 and 'note_255' in rec and attempts(e2) == ['attempt_01'], rec.get('note_255'))
    e3 = ev()
    rc = R.run(['x', A, '--confirmed', '确认'], ev_root=e3, ssh=FakeSSH(raise_timeout=True), scanner=lambda: OK_SCAN,
               which=WHICH_OK, expected_sha=SHA)
    rec = json.loads((e3 / 'check/attempt_01/SSH_EXIT.json').read_text(encoding='utf-8'))
    check('local timeout -> exit 1, note local timeout, partial stdout kept', rc == 1 and rec['note'] == 'local timeout'
          and rec['exit_code'] is None and rec['rows'] == 1, rec.get('note'))
    e4 = ev()
    rc = R.run(['x', A, '--confirmed', '确认'], ev_root=e4, ssh=FakeSSH(out=b'{"section": "nvidia_smi"}\n'),
               scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('exit 0 but no done row -> exit 1', rc == 1, rc)
    # the token scan itself
    planted = {"open(p, 'w')": 'open mode', 'os.kill(1, 9)': 'os.kill', 'import shutil': 'shutil',
               "subprocess.run(['ls'])": 'subprocess.run', 'x.write_text(1)': 'write_text', 'import pickle': 'pickle',
               'import h5py': 'h5py'}
    src = R.REMOTE_SCRIPT.read_text(encoding='utf-8')
    found = {k: bool(R.token_scan(src + '\n' + k + '\n')['problems']) for k in planted}
    check('token scan flags planted violations', all(found.values()), found)
    check('token scan of the real script is clean', not R.token_scan(src)['problems'], R.token_scan(src)['problems'])
    stale = {tok: bool(R.token_scan(src + '\nX = %r\n' % tok)['stale_hits']) for tok in (
        'h5-train-s02-batch-0003-22dd2d1e', 'run-1793324090858532204', 'train-s02-batch-0003-autobot-full',
        '611e9a08aea748da82d08b5ffd6a941d', '2026-10-30 10:00:00', 'driver-run-train-s02-batch-0002-1793324090620804401',
        'serial_config_c2_v4_1.json')}
    check('stale-identifier scan flags every CL v0.87 identifier left in the script', all(stale.values()), stale)
    check('the CL v0.87 remote script itself fails the stale scan',
          bool(R.token_scan((R.T5 / 'cl87_c2_0003_readonly_check/remote_forensics_0003.py').read_text(encoding='utf-8'))['stale_hits']), None)
    old_remote = (R.HERE / 'remote_c2r_0001_readonly.py').read_text(encoding='utf-8')
    old_hits = {h['token'] for h in R.token_scan(old_remote)['forbidden_hits']}
    check('the old P1 remote script (442f6686...) fails the new scan: its timedatectl, realpath, lexists, listdir, walk',
          {'timedatectl', 'realpath', 'lexists', 'os.listdir', 'os.walk'} <= old_hits, sorted(old_hits))
    check('the remote script is the fix version, the old one stays on disk',
          R.REMOTE_SCRIPT.name == 'remote_c2r_0001_readonly_fix2.py'
          and hashlib.sha256((R.HERE / 'remote_c2r_0001_readonly.py').read_bytes()).hexdigest() == '442f668648cb9ea8530bc91e67225a6e861a8cb909663f8fcb9dcb4e8e138735', None)
    check('the fix note is bound', any(p.endswith('APPROVAL_NOTE_CL_v0_90_P1_fix.md') for p, _ in R.BINDINGS), None)
    check('the fix2 note is bound', any(p.endswith('APPROVAL_NOTE_CL_v0_90_P1_fix2.md') for p, _ in R.BINDINGS), None)
    fix1_remote = R.HERE / 'remote_c2r_0001_readonly_fix1.py'
    check('the fix1 remote script stays on disk unchanged',
          hashlib.sha256(fix1_remote.read_bytes()).hexdigest() == '725c04ea21b27e7647acfea11cad5d8eb1a3be901d61e432cb8f52a3c18f81b4', None)
    check('the fix1 remote script fails the new scan: its read loop without a byte limit',
          'iter(lambda' in {h['token'] for h in R.token_scan(fix1_remote.read_text(encoding='utf-8'))['forbidden_hits']}, None)
    old_summary = R.HERE / 'evidence' / 'local_tests_fix1' / 'runner_tests.summary.json'
    old_names = [c['check'] for c in json.loads(old_summary.read_text(encoding='utf-8'))['checks']
                 if not c['check'].startswith('every case of the old suite')]
    # the identity check against poll_011
    poll = (R.T5 / R.POLL_011).read_bytes()
    check('identity constants equal poll_011, item by item', not R.identity_check(src, poll)['problems'], R.identity_check(src, poll))
    swaps = {'UNIT': ("UNIT = 'h5-train-s02-batch-0001-202935bb'", "UNIT = 'h5-train-s02-batch-0003-22dd2d1e'"),
             'RUN': ("RUN = 'run-1793357096154027779'", "RUN = 'run-1793324090858532204'"),
             'BATCH': ("BATCH = 'train-s02-batch-0001'", "BATCH = 'train-s02-batch-0004'"),
             'TOKEN': ("TOKEN = '675f6a5dba724b13a7c382cb01884083'", "TOKEN = '611e9a08aea748da82d08b5ffd6a941d'"),
             'PRODUCT': ("PRODUCT = 'train-s02-batch-0001-autobot-full'", "PRODUCT = 'train-s02-batch-0003-autobot-full-r2'"),
             'RECEIPT_SHA256': ("RECEIPT_SHA256 = 'c8a2e2e0", "RECEIPT_SHA256 = '9af605d4"),
             'DRIVER_LOG': ("DRIVER_LOG = 'driver-run-train-s02-batch-0003", "DRIVER_LOG = 'driver-run-train-s02-batch-0002")}
    res = {}
    for k, (old, new) in swaps.items():
        res[k] = src.count(old) == 1 and k in R.identity_check(src.replace(old, new), poll)['problems']
    check('a remote script pointed at another batch fails the identity check, constant by constant', all(res.values()), res)
    res = R.identity_check(src.replace("UNIT_FULL = UNIT + '.scope'", 'UNIT_FULL = UNIT'), poll)
    check('a unit name without the .scope suffix fails the identity check', 'unit_full_name' in res['problems'], res['problems'])
    # the binding table: full SHAs only
    check('every binding is a full 64-hex SHA (no prefix)', all(re.fullmatch('[0-9a-f]{64}', s) for _, s in R.BINDINGS), None)
    b = R.check_bindings()
    check('every binding equal now, manifest code_files 11/11', not b['problems'] and all(r['equal'] for r in b['manifest_code_files'])
          and len(b['manifest_code_files']) == 11, b['problems'])
    with tempfile.TemporaryDirectory() as tmp:
        bad = R.check_bindings(R.T5, ((R.BINDINGS[0][0], '0' * 64),) + R.BINDINGS[1:])
        check('a differing binding is reported', R.BINDINGS[0][0] in bad['problems'], bad['problems'])
    check('EXPECTED_STDIN_SHA is the current remote script', R.EXPECTED_STDIN_SHA == SHA, [R.EXPECTED_STDIN_SHA, SHA])
    check('the real evidence/check still does not exist after the tests', not real_check.exists(), None)
    missing = sorted(set(old_names) - {c['check'] for c in CHECKS})
    check('every case of the old suite was rerun here (%d cases)' % len(old_names), not missing, missing)
    out ={'runner_sha256': hashlib.sha256(Path(R.__file__).read_bytes()).hexdigest(), 'remote_sha256': SHA,
           'passed': sum(c['ok'] for c in CHECKS), 'total': len(CHECKS), 'checks': CHECKS}
    Path(argv[1]).write_bytes((json.dumps(out, indent=1, ensure_ascii=False, default=str) + '\n').encode('utf-8'))
    for c in CHECKS:
        print(('PASS ' if c['ok'] else 'FAIL ') + c['check'] + ('' if c['ok'] else '  ' + json.dumps(c['detail'], ensure_ascii=False, default=str)[:400]))
    print('RESULT %s %d/%d' % ('PASS' if all(c['ok'] for c in CHECKS) else 'FAIL', out['passed'], out['total']))
    for root in TEMP_ROOTS:  # temporary evidence roots of this test only
        shutil.rmtree(root)


if __name__ == '__main__':
    main(sys.argv)
