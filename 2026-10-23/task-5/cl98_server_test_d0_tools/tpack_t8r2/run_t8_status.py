# -*- coding: utf-8 -*-
"""CL v0.98 T8, the status runner: one read-only SSH per approval, each in its own read_NN group; nothing written on the server, no signal.  The remote file is tpack_t7r1/remote_t7_status.py, byte for byte.  Not approved: only the local listing is.
argv: run_t8_status.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the read came back whole, which says nothing about how the job is doing; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402
import run_t8 as R  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：T8 状态读取'
EXPECTED_STDIN_SHA = 'ab843e4ac98f5f4cfa8e9c47cdf1aabc044b24dadd90fa465c8f10e8b7b6f636'
SSH_TIMEOUT_S = 900  # candidate
LEDGER_PID = 2553001  # D0 report; read_05 saw it alive
CAPS = {'file': 16 << 20, 'total': 96 << 20}  # the exposure table of a whole epoch is about 5.3 MB, the step log about 2.5 MB
JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'stderr.txt', 'terminal.json')
RECORD_NAMES = ('reservation.json', 'RUN_LINEAGE.jsonl', 'run_record.json', 'run_events.jsonl', 'step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'budget_log.jsonl', 'coverage.json', 'verification_record.json', 'timing_rank0.jsonl')
REMOTE_REL = 'cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py'
ALLOWED = (('for base, dirs, names in os.walk(root):', 1),)
COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 0, 'stdin=subprocess.DEVNULL': 1, 'socket.socket(': 0, '.sendall(': 0, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir': 0, 'os.open(': 0, 'os.write': 0}
BINDINGS = (('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_r1_file_list.md', 'c4b05b92ed7cdb3b1305e7e472117ffe24ebae4fed49786d2b0fa2405f58b070'),
            ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md', '7e6b8e7512294eccdf3a0cdb1fa25a64653f3a579ab83329876b43785c31e6f1'),
            (REMOTE_REL, '4d016635c2b1300cf7a0e6430c371f4b52c247261d4dfe1aff5d1aa6713b69e4'))


def make_payload(paths, script_sha, ledger_pid=LEDGER_PID, caps=None, account=C.ACCOUNT, hostname=C.HOSTNAME):
    return {'tool_version': C.TOOL_VERSION, 'gate': 't8_status', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['write_domain'], 'ledger_pid': ledger_pid, 'caps': dict(caps or CAPS),
            'job_files': list(JOB_FILES), 'run_ids': [r[0] for r in R.RUNS], 'log_ids': [s['id'] for s in R.STEPS], 'record_names': list(RECORD_NAMES)}


def build_payload(root, script_sha):
    return make_payload(R.PATHS, script_sha), [], {}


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
    """TERMINAL with its state, RUNNING, or GONE_NO_TERMINAL.  What the job wrote and what ps shows; nothing is concluded beyond that."""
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
    verdict = {'gate': 't8_status', 'job_state': state, 'terminal': terminal, 'ps': [r for r in rows if r.get('section') == 'ps'], 'files': {r['path']: {k: r.get(k) for k in ('state', 'size', 'sent', 'whole', 'sha256')} for r in metas}, 'file_name_map': table,
               'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')], 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'a reading at one moment; it decides nothing'}
    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0
    verdict['summary'] = {'exit': code, 'job_state': state, 'terminal_state': (terminal or {}).get('state'), 'files_read': sum(1 for r in metas if r.get('state') == 'read'), 'mismatch': len(verdict['mismatch'])}
    return verdict, code


GATE = C.Gate('t8_status', APPROVAL_LINE, C.T5 / REMOTE_REL, SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=False)


def next_group(ev):
    """Each read has its own group, so one approval is one read and the earlier ones stay as they are."""
    base = Path(ev) / GATE.name
    used = sorted(int(p.name[5:]) for p in base.glob('read_[0-9][0-9]')) if base.is_dir() else []
    return 'read_%02d' % ((used[-1] if used else 0) + 1)


if __name__ == '__main__':
    evidence = HERE / 'evidence'
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(evidence), attempt_group=next_group(evidence)))
