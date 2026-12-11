"""CL v0.87 local tests of run_forensics_0003.py (Windows, the runner's own platform).  No network: ssh, the
connection listing and `which` are injected; evidence roots are temporary directories.
python -B tests/test_run_forensics_0003.py <out-json>"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import run_forensics_0003 as R  # noqa: E402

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
    TEMP_ROOTS.append(Path(tempfile.mkdtemp(prefix='cl87_runner_test_')))
    return TEMP_ROOTS[-1]


def attempts(root):
    return sorted(p.name for p in (root / 'check').glob('attempt_*')) if (root / 'check').is_dir() else []


def main(argv):
    A = R.APPROVAL_LINE
    # 2: approval line
    e = ev()
    rc = R.run(['x', '批准 CL v0.87 只读取证'], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('wrong approval line -> exit 2', rc == 2 and not attempts(e), rc)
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
    check('one ssh call with the poll_c2 argv, script on stdin, timeout 900',
          len(fake.calls) == 1 and fake.calls[0]['argv'] == R.SSH + [R.REMOTE] and fake.calls[0]['input_sha'] == SHA
          and fake.calls[0]['timeout'] == 900, fake.calls)
    check('PAYLOAD binds stdin SHA, confirmation verbatim and the step-2 results',
          payload.get('stdin_sha256') == SHA and payload.get('confirmation_verbatim') == '确认 (a)(b)'
          and (adir / 'stdin.sha256').read_text(encoding='ascii').strip() == SHA
          and not payload['step2']['bindings']['problems'] and not payload['step2']['token_scan']['problems'], None)
    check('SSH_EXIT: done row, order, old evidence unchanged', exit_rec.get('last_row_is_done')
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
               "subprocess.run(['ls'])": 'subprocess.run', 'x.write_text(1)': 'write_text'}
    src = R.REMOTE_SCRIPT.read_text(encoding='utf-8')
    found = {k: bool(R.token_scan(src + '\n' + k + '\n')['problems']) for k in planted}
    check('token scan flags planted violations', all(found.values()), found)
    check('token scan of the real script is clean', not R.token_scan(src)['problems'], R.token_scan(src)['problems'])
    out = {'runner_sha256': hashlib.sha256(Path(R.__file__).read_bytes()).hexdigest(), 'remote_sha256': SHA,
           'passed': sum(c['ok'] for c in CHECKS), 'total': len(CHECKS), 'checks': CHECKS}
    Path(argv[1]).write_bytes((json.dumps(out, indent=1, ensure_ascii=False, default=str) + '\n').encode('utf-8'))
    for c in CHECKS:
        print(('PASS ' if c['ok'] else 'FAIL ') + c['check'] + ('' if c['ok'] else '  ' + json.dumps(c['detail'], ensure_ascii=False, default=str)[:400]))
    print('RESULT %s %d/%d' % ('PASS' if all(c['ok'] for c in CHECKS) else 'FAIL', out['passed'], out['total']))
    for root in TEMP_ROOTS:  # temporary evidence roots of this test only
        shutil.rmtree(root)


if __name__ == '__main__':
    main(sys.argv)
