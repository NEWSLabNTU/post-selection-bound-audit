# -*- coding: utf-8 -*-
"""CL107 formal v3, the status runner: one read-only SSH per approval.  From cl99_formal/run_formal_status.py (CL v0.99), rebound to the v3
deploy dir, write domain and run id of run_formal_v3.py.  The remote file is remote_formal_v3_status.py: tpack_t7r1/remote_t7_status.py
(4d016635...) plus ps of the job's children and their sessions, nvidia-smi at read time and the size/mtime of each .ckpt (no content).
Nothing is written on the server, nothing is signalled.  Each read has its own approval line, stdin SHA and evidence group, all from
the read number N: approval line 批准 CL107：正式运行 v3 第 N 次状态读取, group status_read_NN, read_no N in the payload (so the stdin
differs per N).  The stdin SHA is computed here and printed; it is not a fixed reviewed value (the remote file stays bound by SHA).
argv: run_formal_v3_status.py N [--retry K] "<approval line>" [--confirmed "<the words of the approval>"]
--retry K (2026-11-09 user, after read 3 timed out on connect): same N, same approval line, same payload and stdin; evidence goes to
status_read_NN/retry_KK/ so the earlier attempt stays as it is.
Exit: 0 the read came back whole (nothing about how the job is doing); 1 the SSH result is not clear; 2 argv; 3 local check;
4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cl98_server_test_d0_tools'))
sys.path.insert(1, str(HERE))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_formal_v3 as R  # noqa: E402  (PATHS, RUN_ID, json_bytes; nothing else is used)

READ_NO_MAX = 99
READ_01_STDIN_SHA = '4ce8ae0776a929893314f33ab8221445453dff2aa213ebd1a8e1d5c8440c72c0'  # read_01, sent by 527abe33 (payload had no read_no)


def approval_line(n):
    return '批准 CL107：正式运行 v3 第 %d 次状态读取' % n


def group(n):
    return 'status_read_%02d' % n
SSH_TIMEOUT_S = 900
LEDGER_PID = 2830719  # CL105 ledger restart; ps only, decides nothing
CAPS = {'file': 16 << 20, 'total': 96 << 20}
JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'stderr.txt', 'terminal.json')
RECORD_NAMES = ('reservation.json', 'RUN_LINEAGE.jsonl', 'run_record.json', 'run_events.jsonl', 'run_end_record.json', 'step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'budget_log.jsonl', 'coverage.json', 'verification_records.jsonl', 'timing_rank0.jsonl')
REMOTE_REL = 'cl107_formal_v3/remote_formal_v3_status.py'
HASH_ONLY_NAMES = ('sample_manifest.jsonl',)  # 2026-11-08 user: sha256 on the server only, never read back
PROC_GAP_S = 30  # 2026-11-08 user: /proc stat twice, 30 s apart
ALLOWED = (('for base, dirs, names in os.walk(root):', 1),)
COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 0, 'stdin=subprocess.DEVNULL': 1, 'socket.socket(': 0, '.sendall(': 0, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir': 0, 'os.open(': 0, 'os.write': 0, 'h5': 0, '.ckpt': 2}
BINDINGS = ((REMOTE_REL, 'b714c7f652eeb284963a1e51117c91a96510c789a73ebded18ba631a89f00026'),
            ('cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py', '4d016635c2b1300cf7a0e6430c371f4b52c247261d4dfe1aff5d1aa6713b69e4'),
            ('cl107_formal_v3/run_formal_v3.py', '4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db'))


def make_payload(paths, script_sha, read_no):
    return {'read_no': read_no, 'tool_version': C.TOOL_VERSION, 'gate': 'formal_status', 'account': C.ACCOUNT, 'hostname': C.HOSTNAME, 'python': paths['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'ledger_pid': LEDGER_PID, 'caps': dict(CAPS),
            'job_files': list(JOB_FILES), 'run_ids': [R.RUN_ID], 'log_ids': [R.RUN_ID], 'record_names': list(RECORD_NAMES), 'hash_only_names': list(HASH_ONLY_NAMES), 'proc_gap_s': PROC_GAP_S}


def payload_builder(read_no):
    def build_payload(root, script_sha):
        return make_payload(R.PATHS, script_sha, read_no), [], {}
    return build_payload


def join_parts(rows):
    parts, total = {}, {}
    for r in rows:
        if r.get('section') == 'file_part':
            parts.setdefault(r['item'], {})[r['part']] = r['b64']
            total[r['item']] = r['parts']
    return {k: b''.join(base64.b64decode(v[i]) for i in range(total[k])) for k, v in parts.items() if set(v) == set(range(total[k]))}


def safe_name(remote_path):
    base = re.sub(r'[^A-Za-z0-9._-]', '_', remote_path.rsplit('/', 1)[-1])[-48:]
    return '%s_%s' % (C.sha(remote_path.encode('utf-8'))[:16], base)


def job_state(rows, contents, payload):
    terminal = contents.get(payload['deploy_dir'] + '/job/terminal.json')
    ps_job = next((r for r in rows if r.get('section') == 'ps' and r.get('who') == 'job'), None)
    if terminal is not None:
        try:
            return 'TERMINAL', json.loads(terminal)
        except ValueError:
            return 'TERMINAL_UNREADABLE', None
    if ps_job and ps_job.get('running'):
        return 'RUNNING', None
    if ps_job:
        return 'GONE_NO_TERMINAL', None
    return 'NOT_KNOWN', None


def judge(rows, payload, result, ev, adir):
    contents = join_parts(rows)
    files_dir = adir / 'files'
    files_dir.mkdir(parents=True, exist_ok=True)
    table = {}
    for remote, data in sorted(contents.items()):
        name = safe_name(remote)
        (files_dir / name).write_bytes(data)
        table[remote] = {'saved_name': name, 'size': len(data), 'sha256': C.sha(data)}
    (files_dir / 'FILE_NAME_MAP.json').write_bytes(R.json_bytes(table))
    state, terminal = job_state(rows, contents, payload)
    metas = [r for r in rows if r.get('section') == 'file_meta']
    verdict = {'gate': 'formal_status', 'job_state': state, 'hash_only': [r for r in rows if r.get('section') == 'hash_only'], 'proc_samples': [r for r in rows if r.get('section') == 'proc_sample'], 'own_gpu_processes': [r for r in rows if r.get('section') in ('own_gpu_process', 'own_gpu_process_summary')], 'terminal': terminal, 'ps': [r for r in rows if r.get('section') == 'ps'], 'nvidia_smi': [r for r in rows if r.get('section') == 'nvidia_smi'], 'ckpt_meta': [r for r in rows if r.get('section') == 'ckpt_meta'],
               'files': {r['path']: {k: r.get(k) for k in ('state', 'size', 'sent', 'whole', 'sha256')} for r in metas}, 'file_name_map': table,
               'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')], 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'a reading at one moment; it decides nothing'}
    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0
    verdict['summary'] = {'exit': code, 'job_state': state, 'terminal_state': (terminal or {}).get('state'), 'files_read': sum(1 for r in metas if r.get('state') == 'read'), 'mismatch': len(verdict['mismatch']), 'ckpt_files': len(verdict['ckpt_meta'])}
    return verdict, code


def gate_for(n):
    """The gate of read N, with its stdin SHA computed by runner_common_cl98.prepare (no network, no write)."""
    g = C.Gate('formal', approval_line(n), C.T5 / REMOTE_REL, SSH_TIMEOUT_S, None, ALLOWED, COUNTS, payload_builder(n), judge, BINDINGS, socket_send=False)
    problems, _step2, _data, stdin_sha, _payload = C.prepare(g)
    g.expected_stdin_sha = stdin_sha
    return g, problems


def parse_read_no(text):
    if not re.fullmatch(r'[1-9][0-9]?', text or ''):
        raise ValueError('N must be 1..%d without leading zeros: %r' % (READ_NO_MAX, text))
    return int(text)

# 2026-11-08 user, in chat: the TWSE poll loop (another session's bash) does not affect this read and is not to be stopped.  Only bash
# processes whose command line holds this marker are taken out of the scan; they are kept in the scan record under user_exempted.
# ssh-family clients and TCP connections to the server still block, as before.
EXEMPT_MARKER = 'kronos_tw/logs/twse_compare.log'


def scanner():
    scan = C.local_scan()
    kept, exempted = [], []
    for p in C.as_list(scan.get('pattern_match')):
        cmd = str(p.get('CommandLine') or '')
        (exempted if EXEMPT_MARKER in cmd and str(p.get('Name', '')).lower() == 'bash.exe' else kept).append(p)
    scan['pattern_match'] = kept
    scan['user_exempted'] = {'marker': EXEMPT_MARKER, 'processes': exempted, 'basis': 'user in chat 2026-11-08: TWSE poll does not affect the read; do not stop it'}
    return scan


def main(argv):
    if len(argv) < 3:
        print('usage: %s N "批准 CL107：正式运行 v3 第 N 次状态读取" [--confirmed "<the words of the approval>"]' % Path(argv[0]).name)
        return 2
    try:
        n = parse_read_no(argv[1])
        retry = None
        if argv[2:3] == ['--retry']:
            retry = parse_read_no(argv[3] if len(argv) > 3 else '')
            argv = argv[:2] + argv[4:]
    except ValueError as exc:
        print('refused: %s' % exc)
        return 2
    if len(argv) < 3:
        print('refused: approval line missing')
        return 2
    gate, problems = gate_for(n)
    if problems:
        print('refused (step 2): %s' % json.dumps(problems, ensure_ascii=False))
        return 3
    grp = group(n) if retry is None else '%s/retry_%02d' % (group(n), retry)
    print('read %d: approval line %r, group %s' % (n, gate.approval_line, grp))
    return C.run_gate(gate, [argv[0]] + argv[2:], ev_root=str(HERE / 'evidence'), attempt_group=grp, scanner=scanner)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
