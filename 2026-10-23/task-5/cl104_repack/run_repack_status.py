# -*- coding: utf-8 -*-
"""CL106r1 repack job, the status runner: one read-only SSH per approval, each in its own read_NN group.  The remote file is
cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py byte for byte (as CL99 run_formal_status.py): it reads the job files of
the phase's deploy dir and, under the write domain, the done records, the per-root verify output and the pilot throughput file,
each under a size cap, plus ps of the job and of the ledger daemon.  Nothing is written on the server, nothing is signalled.
Its loop over run_ids also asks for <deploy_dir>/configs/<id>.json and logs; those come back 'absent' and mean nothing.
argv: run_repack_status.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the read came back whole (nothing about the job's result); 1 the SSH result is not clear; 2 argv; 3 local check;
4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402
import run_repack_start as S  # noqa: E402

PHASES = {
    'pilot': {'approval': '批准 CL106r2：重排试点作业状态读取', 'expected_stdin_sha': '9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f'},
    'rest': {'approval': '批准 CL106r2：重排其余作业状态读取', 'expected_stdin_sha': 'a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c'},
}
SSH_TIMEOUT_S = 300
LEDGER_PID = 2830719  # CL105 restart report (cl102_postrun/LEDGER_RESTART_REPORT_attempt_01.md:45); survival after that SSH unread
CAPS = {'file': 16 << 20, 'total': 96 << 20}
JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'terminal.json', 'stdout.txt', 'stderr.txt', 'order_only.jsonl', 'order_only.stderr')
RECORD_DIRS = ('done', 'verify', 'pilot')
REMOTE_REL = 'cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py'
ALLOWED = (('for base, dirs, names in os.walk(root):', 1),)
COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 0, 'stdin=subprocess.DEVNULL': 1, 'socket.socket(': 0, '.sendall(': 0, 'sqlite3': 0,
          'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir': 0, 'os.open(': 0, 'os.write': 0}
BINDINGS = (('cl104_repack/PROMPT_CL106r1_repack_job_local.md', '381eb62349483afc5e77ad68c9bd9c6a277b4c4f1cb5282f2fdf6a019ec9e1d3'),
            (REMOTE_REL, '4d016635c2b1300cf7a0e6430c371f4b52c247261d4dfe1aff5d1aa6713b69e4'),
            (S.ROOTS_REL, S.ROOTS_SHA))


def record_names(root_ids):
    names = ['throughput.json']
    for rid in root_ids:
        names += [rid + '.json', rid + '.jsonl', rid + '.stderr']
    return names


def make_payload(phase, root_ids, script_sha):
    return {'tool_version': C.TOOL_VERSION, 'gate': 'repack_status_' + phase, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME,
            'python': S.PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': S.PHASES[phase]['deploy_dir'],
            'write_domain': S.PATHS['write_domain'], 'ledger_pid': LEDGER_PID, 'caps': dict(CAPS), 'job_files': list(JOB_FILES),
            'run_ids': list(RECORD_DIRS), 'log_ids': [], 'record_names': record_names(root_ids)}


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
    """TERMINAL with its state, RUNNING, GONE_NO_TERMINAL or NOT_KNOWN: what the job wrote and what ps shows, nothing more."""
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
    (files_dir / 'FILE_NAME_MAP.json').write_bytes(S.json_bytes(table))
    state, terminal = job_state(rows, contents, payload)
    metas = [r for r in rows if r.get('section') == 'file_meta']
    verdict = {'gate': payload['gate'], 'job_state': state, 'terminal': terminal, 'ps': [r for r in rows if r.get('section') == 'ps'],
               'files': {r['path']: {k: r.get(k) for k in ('state', 'size', 'sent', 'whole', 'sha256')} for r in metas}, 'file_name_map': table,
               'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')],
               'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'a reading at one moment; it decides nothing'}
    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0
    verdict['summary'] = {'exit': code, 'job_state': state, 'terminal_state': (terminal or {}).get('state'),
                          'files_read': sum(1 for r in metas if r.get('state') == 'read'), 'mismatch': len(verdict['mismatch'])}
    return verdict, code


def gate(phase):
    def build(root, script_sha):
        doc = json.loads((root / S.ROOTS_REL).read_bytes().decode('utf-8'))
        return make_payload(phase, [r['root_id'] for r in doc['roots']], script_sha), [], {'phase': phase}
    return C.Gate('repack_status_' + phase, PHASES[phase]['approval'], C.T5 / REMOTE_REL, SSH_TIMEOUT_S, PHASES[phase]['expected_stdin_sha'],
                  ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)


GATES = {PHASES[p]['approval']: gate(p) for p in PHASES}


def next_group(ev, name):
    """Each read is its own group: one approval, one read; earlier reads stay as they are."""
    base = Path(ev) / name
    used = sorted(int(p.name[5:]) for p in base.glob('read_[0-9][0-9]')) if base.is_dir() else []
    return 'read_%02d' % ((used[-1] if used else 0) + 1)


if __name__ == '__main__':
    g = GATES.get(sys.argv[1] if len(sys.argv) > 1 else None)
    if g is None:
        print('refused: argv[1] must be one of %s' % json.dumps(sorted(GATES), ensure_ascii=False))
        raise SystemExit(2)
    evidence = HERE / 'evidence'
    raise SystemExit(C.run_gate(g, sys.argv, ev_root=str(evidence), attempt_group=next_group(evidence, g.name)))
