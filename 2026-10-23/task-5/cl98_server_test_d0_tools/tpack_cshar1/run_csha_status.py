# -*- coding: utf-8 -*-
"""CL v0.98 CSHA, the status runner: one read-only SSH per approval, each in its own read_NN group; nothing written on the server, no signal.  The remote file is tpack_t7r1/remote_t7_status.py, byte for byte: the same mechanism, with no runs named.  Not approved: only the local listing is.
argv: run_csha_status.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the read came back whole, which says nothing about the digests; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402
import run_csha as R  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：CSHA 状态读取'
EXPECTED_STDIN_SHA = 'baead50dda170e935f21692d4641892eb1fbbfb9813203e3311ced9d0b50a35f'
SSH_TIMEOUT_S = 900  # prompt section 4
LEDGER_PID = 2553001  # D0 report; read_05 saw it alive
CAPS = {'file': 8 << 20, 'total': 64 << 20}
JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'results.jsonl', 'stderr.txt', 'terminal.json')
REMOTE_REL = 'cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py'
ALLOWED = (('for base, dirs, names in os.walk(root):', 1),)
COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 0, 'stdin=subprocess.DEVNULL': 1, 'socket.socket(': 0, '.sendall(': 0, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir': 0, 'os.open(': 0, 'os.write': 0}
BINDINGS = (('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_r1_file_list.md', 'c4b05b92ed7cdb3b1305e7e472117ffe24ebae4fed49786d2b0fa2405f58b070'),
            ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md', '7e6b8e7512294eccdf3a0cdb1fa25a64653f3a579ab83329876b43785c31e6f1'),
            (REMOTE_REL, '4d016635c2b1300cf7a0e6430c371f4b52c247261d4dfe1aff5d1aa6713b69e4'))


def make_payload(paths, script_sha, ledger_pid=LEDGER_PID, caps=None, account=C.ACCOUNT, hostname=C.HOSTNAME):
    return {'tool_version': C.TOOL_VERSION, 'gate': 'csha_status', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': paths['deploy_dir'], 'write_domain': paths['deploy_dir'] + '/job', 'ledger_pid': ledger_pid, 'caps': dict(caps or CAPS),
            'job_files': list(JOB_FILES), 'run_ids': [], 'log_ids': [], 'record_names': []}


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
    """TERMINAL with its state, RUNNING, or GONE_NO_TERMINAL.  What the job wrote and what ps shows; nothing is concluded beyond that.  An external wait running out is none of these: it never says the job ended."""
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


def result_rows(contents, payload):
    """A line that does not parse (a write cut short, or a read in the middle of one) stays visible as a row that is not a digest."""
    raw = contents.get(payload['deploy_dir'] + '/job/results.jsonl') or b''
    out = []
    for line in raw.decode('utf-8', 'replace').splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except ValueError:
                out.append({'conclusion': 'unparsable_line', 'why': line[:200]})
    return out


def registerable(state, terminal, results):
    """Only a group that completed may go on to the freeze candidate as a whole.  Otherwise the finished digests are listed, and the verdict says the group did not pass."""
    whole = state == 'TERMINAL' and (terminal or {}).get('state') == 'completed' and (terminal or {}).get('group_passed') is True and len(results) == (terminal or {}).get('targets_total') and all(r.get('conclusion') == 'read' and r.get('sha256') for r in results)
    return {'group_passed': whole, 'digests_read': sum(1 for r in results if r.get('conclusion') == 'read'), 'anomalies': [{k: r.get(k) for k in ('index', 'path', 'conclusion', 'why', 'voided_sha256')} for r in results if r.get('conclusion') != 'read']}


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
    results = result_rows(contents, payload)
    verdict = {'gate': 'csha_status', 'job_state': state, 'terminal': terminal, 'register': registerable(state, terminal, results), 'ps': [r for r in rows if r.get('section') == 'ps'], 'files': {r['path']: {k: r.get(k) for k in ('state', 'size', 'sent', 'whole', 'sha256')} for r in metas}, 'file_name_map': table,
               'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')], 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'a reading at one moment; it decides nothing'}
    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0
    verdict['summary'] = {'exit': code, 'job_state': state, 'terminal_state': (terminal or {}).get('state'), 'group_passed': verdict['register']['group_passed'], 'digests_read': verdict['register']['digests_read'], 'files_read': sum(1 for r in metas if r.get('state') == 'read'), 'mismatch': len(verdict['mismatch'])}
    return verdict, code


GATE = C.Gate('csha_status', APPROVAL_LINE, C.T5 / REMOTE_REL, SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=False)


def next_group(ev):
    """Each read has its own group, so one approval is one read and the earlier ones stay as they are."""
    base = Path(ev) / GATE.name
    used = sorted(int(p.name[5:]) for p in base.glob('read_[0-9][0-9]')) if base.is_dir() else []
    return 'read_%02d' % ((used[-1] if used else 0) + 1)


if __name__ == '__main__':
    evidence = HERE / 'evidence'
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(evidence), attempt_group=next_group(evidence)))
