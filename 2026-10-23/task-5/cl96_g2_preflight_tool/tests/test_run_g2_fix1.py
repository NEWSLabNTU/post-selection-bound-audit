"""CL v0.96 fix1 local tests of run_g2_preflight_fix1.py (Windows, the runner's own platform).  No network: ssh, the connection listing and
`which` are injected; evidence roots are temporary directories under cl96_g2_preflight_tool/tests/_tmp, removed at the end.
python -B tests/test_run_g2_fix1.py <out-json>"""
import base64
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
if os.environ.get('CL96_RUNNER_UNDER_TEST'):  # mutation_check.py: a weakened copy; the real file is not changed
    _spec = importlib.util.spec_from_file_location('run_g2_preflight', os.environ['CL96_RUNNER_UNDER_TEST'])
    R = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(R)
    R.HERE, R.T5 = HERE, HERE.parent
else:
    import run_g2_preflight_fix1 as R  # noqa: E402
R.REMOTE_SCRIPT = HERE / 'remote_g2_preflight_fix1.py'
T5 = HERE.parent
TMP = HERE / 'tests' / '_tmp'
A = R.APPROVAL_LINE
OK_SCAN = {'vpn': [{'Name': 'NEWSLAB442', 'ConnectionStatus': 'Connected'}], 'vpn_all_user': [],
           'find_route': [{'InterfaceAlias': 'NEWSLAB442', 'IPAddress': '192.168.42.1'}], 'exact_name': [],
           'pattern_match': [], 'tcp_to_server': [], 'python': [], 'process_total': 1}
WHICH_OK = lambda name: R.SSH_EXE
CHECKS = []
BASE_RAW = (T5 / R.BASE_REL).read_bytes()
CAND_RAW = (T5 / R.CANDIDATE_REL).read_bytes()
SCAN_PAYLOAD = json.loads((T5 / R.SCAN_PAYLOAD_REL).read_bytes().decode('utf-8'))


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else str(detail)[:800]})


def sha(b):
    return hashlib.sha256(b).hexdigest()


class FakeSSH:
    def __init__(self, rc=0, out=None, err=b'', raise_timeout=False, partial=b'{"section": "nvidia_smi"}\n'):
        self.rc, self.err, self.raise_timeout, self.partial = rc, err, raise_timeout, partial
        self.out = out if out is not None else b'{"section": "nvidia_smi"}\n{"section": "done"}\n'
        self.calls = []

    def __call__(self, argv, input=None, capture_output=None, timeout=None):
        self.calls.append({'argv': argv, 'input': input, 'timeout': timeout})
        if self.raise_timeout:
            raise subprocess.TimeoutExpired(argv, timeout, output=self.partial, stderr=b'')
        return subprocess.CompletedProcess(argv, self.rc, self.out, self.err)


def ev():
    return Path(tempfile.mkdtemp(prefix='ev_', dir=str(TMP)))


def attempts(root):
    return sorted(p.name for p in (root / 'g2').glob('attempt_*')) if (root / 'g2').is_dir() else []


def real_stdin():
    check_row, cand = R.check_candidate(BASE_RAW, CAND_RAW)
    payload = R.build_payload(cand, SCAN_PAYLOAD)
    return R.stdin_bytes(payload, R.REMOTE_SCRIPT.read_bytes()), payload, cand, check_row


def edited(fn):
    doc = json.loads(CAND_RAW.decode('utf-8'))
    fn(doc)
    return json.dumps(doc, indent=1, sort_keys=True).encode('utf-8')


def run_quiet(*a, **k):
    return R.run(*a, **k)


def main(argv):
    shutil.rmtree(str(TMP), ignore_errors=True)
    TMP.mkdir(parents=True)
    real_ev = HERE / 'evidence'
    check('no real evidence dir exists: no SSH attempt registered, no scan saved', not real_ev.exists(), str(real_ev))
    stdin, payload, cand, cand_row = real_stdin()
    SHA = sha(stdin)
    R.snapshot_old_evidence.manifest = lambda: b'stub'  # hashing every old evidence file once is left to the last case

    # --- approval line and arguments
    e = ev()
    kw = dict(ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    for label, args in (('the CL v0.90 approval line', ['x', '批准 CL v0.90：0001 失败只读核查']), ('the local-preparation line', ['x', '批准 CL v0.96：G2 预检工具本地准备']), ('the fix1 preparation line', ['x', '批准 CL v0.96 fix1：G2 预检工具本地补漏修订']),
                        ('--confirmed without text', ['x', A, '--confirmed']), 
                        ('a timeout given on the command line', ['x', A, '--confirmed', 'ok', '--ssh-timeout-s', '900']),
                        ('a blank confirmation', ['x', A, '--confirmed', '  '])):
        fake = FakeSSH()
        rc = R.run(args, ssh=fake, **kw)
        check('%s -> exit 2, no attempt, no ssh' % label, rc == 2 and not attempts(e) and not fake.calls, rc)
    # --- stdin SHA
    fake = FakeSSH()
    rc = R.run(['x', A, '--confirmed', 'ok'], ev_root=e, ssh=fake, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha='0' * 64)
    check('stdin SHA differs from the reviewed one -> exit 3, no attempt, no ssh', rc == 3 and not attempts(e) and not fake.calls, rc)
    # --- candidate: real one
    check('real candidate: structural difference exactly $.acceptance[1]', cand_row['structural_difference'] == ['$.acceptance[1]'] and not cand_row['problems'], cand_row)
    check('real candidate: no repeated batch_id', len(set(cand_row['acceptance_batch_ids'])) == len(cand_row['acceptance_batch_ids']) == 2)
    check('real candidate: SHA 629c3473..., base 0dc9a652...', cand_row['candidate_sha256'].startswith('629c3473') and cand_row['base_sha256'].startswith('0dc9a652'))
    hist = R.check_history((T5 / R.CL90_STDOUT_REL).read_bytes())
    bad_rows = [json.loads(l) for l in (T5 / R.CL90_STDOUT_REL).read_bytes().decode('utf-8').splitlines()]
    row_ck = next(r for r in bad_rows if r.get('item') == R.CHECKER_NAME)
    doc_ck = json.loads(row_ck['text'])
    doc_ck['batches'][0]['identities']['sha256'] = 'f' * 64
    row_ck['text'] = json.dumps(doc_ck)
    bad_hist = R.check_history('\n'.join(json.dumps(r) for r in bad_rows).encode('utf-8'))
    check('history evidence with another identities SHA is reported by name', 'identities_sha256' in bad_hist['problems'], bad_hist['problems'])
    check('history evidence: receipt, checker_plan, target and the 10,791,865,942 B length are as the tool binds', not hist['problems'] and hist['pairs']['h5_bytes']['evidence'] == 10791865942, hist['pairs'])
    # --- candidate: anything else is refused, and changes the binding
    for label, fn in (('a change outside acceptance[1]', lambda d: d.__setitem__('external_inflight_bytes', 1)),
                      ('a change in sequence', lambda d: d['sequence'][0].__setitem__('task_id', 'other')),
                      ('a change in acceptance[0]', lambda d: d['acceptance'][0].__setitem__('token', 'f' * 32)),
                      ('a third acceptance entry', lambda d: d['acceptance'].append({'batch_id': 'x'})),
                      ('another token in acceptance[1]', lambda d: d['acceptance'][1].__setitem__('token', 'f' * 32)),
                      ('another tree value in acceptance[1]', lambda d: d['acceptance'][1].__setitem__('expected_tree_state_sha256', 'f' * 64)),
                      ('another receipt SHA in acceptance[1]', lambda d: d['acceptance'][1]['close_receipt'].__setitem__('sha256', 'f' * 64)),
                      ('another output root in acceptance[1]', lambda d: d['acceptance'][1].__setitem__('output_root', '/mnt/disk1/other')),
                      ('a repeated batch_id', lambda d: d['acceptance'][1].__setitem__('batch_id', d['acceptance'][0]['batch_id'])),
                      ('an extra key in acceptance[1]', lambda d: d['acceptance'][1].__setitem__('extra', 1))):
        raw = edited(fn)
        fake = FakeSSH()
        e2 = ev()
        rc = R.run(['x', A, '--confirmed', 'ok'], ev_root=e2, ssh=fake, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA, cand_sha=sha(raw), cand_override=raw)
        check('candidate with %s, its own SHA accepted as bound -> exit 3, no attempt, no ssh' % label, rc == 3 and not attempts(e2) and not fake.calls, rc)
        row, _ = R.check_candidate(BASE_RAW, raw, cand_sha=sha(raw))
        check('candidate with %s: check_candidate itself reports it' % label, bool(row['problems']), row)
    raw = CAND_RAW + b'\n'
    rc = R.run(['x', A], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA, cand_override=raw)
    check('candidate with other bytes, same content, under the bound SHA -> exit 3', rc == 3, rc)
    rc = R.run(['x', A], ev_root=e, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA, base_sha='0' * 64)
    check('base SHA not the bound one -> exit 3', rc == 3, rc)
    # a candidate that is valid in itself but differs still changes the stdin: the old approval cannot carry it
    other = edited(lambda d: d['acceptance'][1].__setitem__('token', 'f' * 32))
    _, cand2 = R.check_candidate(BASE_RAW, other, cand_sha=sha(other))
    stdin2 = R.stdin_bytes(R.build_payload(cand2, SCAN_PAYLOAD, sha(other)), R.REMOTE_SCRIPT.read_bytes())
    check('a changed candidate changes the stdin SHA', sha(stdin2) != SHA)
    check('check_candidate itself reports other bytes under the bound SHA', any('candidate config SHA' in x for x in R.check_candidate(BASE_RAW, CAND_RAW + b'\n')[0]['problems']))
    dup = edited(lambda d: d['acceptance'][1].__setitem__('batch_id', d['acceptance'][0]['batch_id']))
    check('check_candidate itself names a repeated batch_id', any('repeated' in x for x in R.check_candidate(BASE_RAW, dup, cand_sha=sha(dup))[0]['problems']))
    p2 = R.build_payload(cand2, SCAN_PAYLOAD, sha(other))
    check('the payload batch fields follow the candidate, not a constant', p2['batch']['token'] == 'f' * 32 and p2['candidate']['acceptance_1']['token'] == 'f' * 32 and p2['candidate']['sha256'] == sha(other))
    same_values = edited(lambda d: None)
    _, cand3 = R.check_candidate(BASE_RAW, same_values, cand_sha=sha(same_values))
    stdin3 = R.stdin_bytes(R.build_payload(cand3, SCAN_PAYLOAD, sha(same_values)), R.REMOTE_SCRIPT.read_bytes())
    check('candidate bytes changed with equal values also change the stdin SHA (its SHA is in the payload)', sha(stdin3) != SHA)
    check('stdin generation is deterministic', sha(real_stdin()[0]) == SHA)
    # --- stdin content
    first, rest = stdin.split(b'\n', 1)
    check('stdin: one assignment line, then the script byte for byte', first.startswith(b"PAYLOAD_B64 = '") and rest == R.REMOTE_SCRIPT.read_bytes())
    decoded = json.loads(base64.b64decode(first[len("PAYLOAD_B64 = '"):-1]).decode('utf-8'))
    a1 = json.loads(CAND_RAW.decode('utf-8'))['acceptance'][1]
    check('stdin: the embedded acceptance_1 equals the candidate file field by field', decoded['candidate']['acceptance_1'] == a1)
    check('stdin: batch fields equal the candidate', all(decoded['batch'][k] == a1[k] for k in ('batch_id', 'token', 'output_root', 'close_receipt', 'expected_tree_state_sha256')))
    check('stdin: labelled 候选值，未部署', decoded['candidate']['label'] == '候选值，未部署')
    check('stdin: carries the two SHAs', decoded['candidate']['sha256'] == sha(CAND_RAW) and decoded['base_config']['sha256'] == sha(BASE_RAW))
    check('stdin: holds no whole candidate config', 'sequence' not in decoded['candidate'] and len(stdin) < 200000)
    check('payload: 0.h5 limit is the bound length, no margin', decoded['h5'] == {'name': '0.h5', 'bytes': 10791865942})
    check('payload: checker_plan and target SHAs', decoded['checker_plan']['sha256'].startswith('7e71010c') and decoded['checker_plan']['target_sha256'].startswith('0f6540fe'))
    check('payload: the server config name is the deployed one', decoded['base_config']['path'].endswith('/runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json'))
    check('payload: the existing acceptance is only 0008', decoded['base_config']['acceptance_batch_ids'] == ['train-s02-batch-0008'])
    check('payload: task id from the candidate sequence', decoded['batch']['task_id'] == 'cl63-train-s02-batch-0001-autobot-full')
    groups = {}
    for f in decoded['code_files']:
        groups.setdefault(f['group'], []).append(f)
    check('payload: 14 code-dir files, common_utils under unitraj_root, cross_stage_ledger under c_dir', len(groups['code_dir']) == 14 and groups['unitraj_root'][0]['path'].endswith('/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py') and groups['c_dir'][0]['path'].endswith('/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py'), {k: len(v) for k, v in groups.items()})
    by_name = {}
    for rel, digest in R.BINDINGS:
        by_name[rel.rsplit('/', 1)[-1]] = digest
    wrong = [f['rel'] for f in decoded['code_files'] if f['rel'] != R.CROSS_STAGE_NAME and by_name.get(f['rel'].rsplit('/', 1)[-1]) != f['sha256']]
    check('payload: every code SHA equals the bound local copy', not wrong and next(f for f in decoded['code_files'] if f['rel'] == R.CROSS_STAGE_NAME)['sha256'] == R.CROSS_STAGE_SHA, wrong)
    ref = json.loads(CAND_RAW.decode('utf-8'))['signature_reference_batch6_sample']
    check('payload: both batch-6 files, path and SHA from the config', all(decoded['reference'][k]['path'] == ref[k]['path'] and decoded['reference'][k]['sha256'] == ref[k]['sha256'] for k in ('h5', 'file_list')))
    check('payload: batch-6 sizes from the bound CL88.1 preflight (the config holds none)', decoded['reference']['h5']['bytes'] == 587773202 and decoded['reference']['file_list']['bytes'] == 924179 and decoded['reference']['h5']['bytes_source'] == R.CL88_STDOUT_REL)
    tampered_ref = json.loads(CAND_RAW.decode('utf-8'))
    tampered_ref['signature_reference_batch6_sample']['h5']['sha256'] = 'f' * 64
    try:
        R.reference_sizes(tampered_ref, (T5 / R.CL88_STDOUT_REL).read_bytes())
        check('a config SHA differing from the CL88.1 evidence is refused', False)
    except ValueError:
        check('a config SHA differing from the CL88.1 evidence is refused', True)
    inputs = {f['rel']: f for f in decoded['bound_inputs']}
    entry = next(e for e in cand['sequence'] if e['batch_id'] == a1['batch_id'])
    check('payload: identities path and SHA as checker_plan records', inputs['identities.json']['sha256'].startswith('33374d6d') and inputs['identities.json']['path'] == a1['output_root'] + '/identities.json')
    check('payload: the five inputs come from the config', all(inputs[n]['path'] == entry[n]['path'] and inputs[n]['sha256'] == entry[n]['sha256'] for n in ('scene_manifest', 'start_tokens', 'a_targets', 'dataset_mapping')) and inputs['a_ego_exclusions']['sha256'] == cand['a_ego_exclusions']['sha256'])
    check('payload: the 0008 record under the config token, SHA e85e1ae1...', inputs['acceptance_record_train-s02-batch-0008']['path'].endswith('/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json') and inputs['acceptance_record_train-s02-batch-0008']['sha256'].startswith('e85e1ae1'))
    check('payload: provenance registered size', decoded['provenance'] == {'name': 'provenance.jsonl', 'bytes': 7306464})
    check('payload: isolation root as in the bound CL88.1 payload', decoded['isolation_root'] == '/mnt/disk1/thsxw/unitraj_av2_v1/isolation')
    # --- token scan of the real script and of tampered ones
    src = R.REMOTE_SCRIPT.read_bytes().decode('utf-8')
    scan = R.token_scan(src)
    check('token scan of the real script: clean', not scan['problems'], scan['problems'])
    check('payload check of the real script: no batch identity written in it', not R.check_payload(decoded, cand, src)['problems'], R.check_payload(decoded, cand, src))
    for label, extra in (('open for writing', "\nopen(path, 'wb')\n"), ('a default-mode open', "\nopen(path)\n"), ('os.remove', '\nos.remove(path)\n'), ('a second send', "\ns.sendall(b'x')\n"), ('another request', "\ns.sendall(b'{}')\n"),
                         ('a second readlink', "\nos.readlink(path)\n"), ('a second sqlite connect', "\nsqlite3.connect(path)\n"), ('a write statement', '\ncon.execute("UPDATE reservations SET x=1")\n'),
                         ('another SELECT', '\ncon.execute("SELECT 1")\n'), ('torch', '\nimport torch\n'), ('h5py', '\nimport h5py\n'), ('the driver module', '\nimport serial_driver\n'), ('shared_budget on the server', '\nimport shared_budget\n'),
                         ('a non-ASCII line', '\n# \u5019\n'), ('accept_residual', '\naccept_residual()\n'), ('a subprocess.run', '\nsubprocess.run(x)\n'), ('kill', '\nos.kill(1, 9)\n'), ('timedatectl', "\nrun_cmd(['timedatectl'])\n"), ('a journal search', "\nrun_cmd(['journalctl'])\n"), ('dmesg', "\nrun_cmd(['dmesg'])\n"), ('os.walk', '\nos.walk(x)\n')):
        check('token scan refuses %s' % label, bool(R.token_scan(src + extra)['problems']), extra)
    for label, extra in (('a token', "\nT = '675f6a5dba724b13a7c382cb01884083'\n"), ('a SHA', "\nT = '25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0'\n"), ('a batch id', "\nT = 'train-s02-batch-0001'\n"), ('a server path', "\nT = '/mnt/disk1/thsxw'\n")):
        check('payload check refuses %s written in the script' % label, bool(R.check_payload(decoded, cand, src + extra)['problems']))
    tampered = dict(decoded, batch=dict(decoded['batch'], token='f' * 32))
    check('payload check refuses a field differing from the candidate', bool(R.check_payload(tampered, cand, src)['problems']))
    bad_bindings = R.BINDINGS[:1] + ((R.BINDINGS[1][0], '0' * 64),)
    e2 = ev()
    rc = R.run(['x', A], ev_root=e2, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA, bindings=bad_bindings)
    check('a binding with another SHA -> exit 3', rc == 3, rc)
    # --- listing step
    e2 = ev()
    rc = R.run(['x', A], ev_root=e2, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('real bindings, real candidate, no confirmation -> listing saved, exit 5, no attempt dir', rc == 5 and not attempts(e2) and len(list((e2 / 'local_scan').glob('scan_*.json'))) == 1, rc)
    for label, sc, which in (('VPN disconnected', dict(OK_SCAN, vpn=[{'Name': 'NEWSLAB442', 'ConnectionStatus': 'Disconnected'}]), WHICH_OK),
                             ('ssh.exe running', dict(OK_SCAN, exact_name=[{'ProcessId': 7, 'Name': 'ssh.exe'}]), WHICH_OK),
                             ('process naming the server', dict(OK_SCAN, pattern_match=[{'ProcessId': 8, 'Name': 'x.exe', 'CommandLine': 'x thsxw@10.4.42.243'}]), WHICH_OK),
                             ('TCP to server', dict(OK_SCAN, tcp_to_server=[{'RemoteAddress': '10.4.42.243', 'RemotePort': 22}]), WHICH_OK),
                             ('ssh resolves to Git ssh', OK_SCAN, lambda n: r'C:\Program Files\Git\usr\bin\ssh.exe')):
        fake = FakeSSH()
        e2 = ev()
        rc = R.run(['x', A, '--confirmed', '确认'], ev_root=e2, ssh=fake, scanner=lambda sc=sc: sc, which=which, expected_sha=SHA)
        check('confirmed but %s -> exit 5, no attempt, no ssh' % label, rc == 5 and not attempts(e2) and not fake.calls, rc)
    # --- one attempt
    fake = FakeSSH()
    e2 = ev()
    rc = R.run(['x', A, '--confirmed', '确认 (a)(b)'], ev_root=e2, ssh=fake, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    adir = e2 / 'g2' / 'attempt_01'
    files = sorted(p.name for p in adir.iterdir()) if adir.is_dir() else []
    check('one attempt: its files, one ssh', files == ['G2_JUDGEMENT.json', 'PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.txt', 'stdin.sha256', 'stdout.jsonl'] and len(fake.calls) == 1, files)
    call = fake.calls[0] if fake.calls else {'argv': [''], 'input': None, 'timeout': None}
    check('one attempt: stdin is exactly the bound bytes', call['input'] == stdin and sha(call['input']) == SHA)
    check('one attempt: the timeout is 7,200 s (fix1 note item 3)', call['timeout'] == 7200 == R.SSH_TIMEOUT_S)
    check('one attempt: remote command is the config python with -B -I -S -, no product path, no write mode', call['argv'][-1] == cand['python'] + ' -B -I -S -' and 'data/h5' not in ' '.join(call['argv']), call['argv'])
    check('one attempt: scanty rows are unknown, not a pass -> exit 6', rc == 6, rc)
    verdict = json.loads((adir / 'G2_JUDGEMENT.json').read_text(encoding='utf-8'))
    check('one attempt: judgement UNKNOWN_PRESENT, nothing about a later time', verdict['overall'] == 'UNKNOWN_PRESENT' and 'this one observation' in verdict['scope'], verdict['overall'])
    pay = json.loads((adir / 'PAYLOAD.json').read_text(encoding='utf-8'))
    check('one attempt: confirmation recorded verbatim, timeout recorded', pay['confirmation_verbatim'] == '确认 (a)(b)' and pay['timeout_s'] == 7200 and pay['stdin_sha256'] == SHA)
    fake2 = FakeSSH()
    rc = R.run(['x', A, '--confirmed', 'again'], ev_root=e2, ssh=fake2, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('a second run after an attempt -> exit 4, no ssh, nothing cleaned', rc == 4 and not fake2.calls and files == sorted(p.name for p in adir.iterdir()), rc)
    rc = R.run(['x', A], ev_root=e2, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
    check('a listing-only run after an attempt -> exit 4', rc == 4, rc)
    done_exit = json.loads((adir / 'SSH_EXIT.json').read_text(encoding='utf-8'))
    check('a clean run does not record remote_completion_unknown', done_exit['remote_completion_unknown'] is False)
    for label, fake, want, unknown in (('exit 255, no output', FakeSSH(rc=255, out=b'', err=b'x'), 1, True), ('a remote failure with a done row', FakeSSH(rc=3), 1, False), ('no done row', FakeSSH(out=b'{"section": "nvidia_smi"}\n'), 1, True), ('a local timeout', FakeSSH(raise_timeout=True), 1, True),
                                       ('a local timeout after the done row', FakeSSH(raise_timeout=True, partial=b'{"section": "done"}\n'), 1, True), ('exit 255 after the done row', FakeSSH(rc=255), 1, True)):
        e2 = ev()
        rc = R.run(['x', A, '--confirmed', 'ok'], ev_root=e2, ssh=fake, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
        check('%s -> exit %d, one call, attempt dir stays' % (label, want), rc == want and len(fake.calls) == 1 and attempts(e2) == ['attempt_01'], rc)
        ex = json.loads((e2 / 'g2' / 'attempt_01' / 'SSH_EXIT.json').read_text(encoding='utf-8'))
        check('%s: remote_completion_unknown = %s, evidence saved' % (label, unknown), ex['remote_completion_unknown'] is unknown and (e2 / 'g2' / 'attempt_01' / 'stdout.jsonl').is_file() and (e2 / 'g2' / 'attempt_01' / 'G2_JUDGEMENT.json').is_file(), ex.get('remote_completion_unknown'))
        check('%s: a second call is refused, no retry' % label, R.run(['x', A, '--confirmed', 'ok'], ev_root=e2, ssh=fake, scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA) == 4 and len(fake.calls) == 1)
    saved = R.judge
    for overall, want in (('ALL_CRITERIA_TRUE', 0), ('STOP', 6), ('UNKNOWN_PRESENT', 6)):
        R.judge = lambda rows, p, sb, overall=overall: {'overall': overall, 'false': [], 'unknown': [], 'scope': 's', 'criteria': []}
        e2 = ev()
        rc = R.run(['x', A, '--confirmed', 'ok'], ev_root=e2, ssh=FakeSSH(), scanner=lambda: OK_SCAN, which=WHICH_OK, expected_sha=SHA)
        check('judgement %s -> exit %d' % (overall, want), rc == want, rc)
    R.judge = saved
    check('compile is in memory: no .pyc next to the script', not list(HERE.glob('**/*.pyc')))
    if not os.environ.get('CL96_RUNNER_UNDER_TEST'):
        check('the runner as delivered binds the real stdin', R.EXPECTED_STDIN_SHA == SHA, (R.EXPECTED_STDIN_SHA, SHA))
    check('still no real evidence dir after the tests', not real_ev.exists())
    shutil.rmtree(str(TMP), ignore_errors=True)
    failed = [c for c in CHECKS if not c['ok']]
    out = {'total': len(CHECKS), 'passed': len(CHECKS) - len(failed), 'failed': failed, 'checks': [c['check'] for c in CHECKS], 'stdin_sha256': SHA, 'python': sys.version}
    sys.__stdout__.write(json.dumps({'total': out['total'], 'passed': out['passed'], 'stdin_sha256': SHA, 'failed': failed}, ensure_ascii=True, indent=0) + '\n')
    if len(argv) > 1:
        Path(argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    return 0 if not failed else 1


if __name__ == '__main__':
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = main(sys.argv)
    raise SystemExit(code)
