"""CL v0.98 T7r2, the stop runner for the waiting job of the earlier version: one SSH per approval, each in its own try_NN group, at most one SIGTERM to one recorded process.  Not approved: only the local listing (no --confirmed) is covered by the local note.
argv: run_t7_stop_old.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 signalled and seen gone; 6 nothing was sent; 7 signalled and still there, nothing more sent; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(1, str(HERE))
import runner_common_cl98 as C  # noqa: E402
import run_t7 as R  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：T7 旧等卡作业停止'
EXPECTED_STDIN_SHA = 'b52ea339c514185583cc17dbb352df97d80a0b9e91115a9cd68802587dbf86fb'
SSH_TIMEOUT_S = 300  # proposed
GUARD_S = 120  # no signal this close to the job's next look at the card
WAIT_GONE_S, POLL_S = 30, 0.2
OLD_INTERVAL_S = 1800  # tpack_t7r1
OLD_DEPLOY_DIR = R.P + '/code/task_CL98_entry_rev9_t7'
OLD_WRITE_DOMAIN = R.P + '/runtime/task_CL98_t7'
ALLOWED = (("os.kill(JOB['pid'], 15)", 1),)
COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 0, 'stdin=subprocess.DEVNULL': 1, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 1, 'os.unlink': 0, 'os.remove': 0, 'os.mkdir': 0, 'os.open(': 0, 'os.write': 0}
BINDINGS = (('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_T7r2_local.md', R.NOTE_R2_SHA), (R.EARLIER_EVIDENCE, R.EARLIER_EVIDENCE_SHA))


def make_payload(job, script_sha, account=C.ACCOUNT, hostname=C.HOSTNAME, python=None, socket_path=None, guard_s=GUARD_S, wait_gone_s=WAIT_GONE_S, poll_s=POLL_S):
    return {'tool_version': C.TOOL_VERSION, 'gate': 't7_stop_old', 'account': account, 'hostname': hostname, 'python': python or R.PATHS['interpreter'], 'remote_script_sha256': script_sha, 'job': dict(job), 'guard_s': guard_s, 'wait_gone_s': wait_gone_s, 'poll_s': poll_s,
            'run_ids': [r[0] for r in R.RUNS], 'log_ids': [s['id'] for s in R.STEPS if 'id' in s], 'ledger': {'socket': socket_path or R.PATHS['socket'], 'stage': R.STAGE}}


def build_payload(root, script_sha):
    old = R.EARLIER_JOBS[0]
    return make_payload(dict(old, deploy_dir=OLD_DEPLOY_DIR, write_domain=OLD_WRITE_DOMAIN, interval_s=OLD_INTERVAL_S), script_sha), R.earlier_job_problems(root), {}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 't7_stop_old', 'reached': done.get('reached'), 'signal_sent': done.get('signal_sent'), 'gone': done.get('gone'), 'reason': done.get('reason'), 'checks': [r for r in rows if r.get('section') == 'check'], 'signal': C.one(rows, 'signal'), 'after': C.one(rows, 'after'), 'remote_completion_unknown': result.get('remote_completion_unknown'),
               'scope': 'whether the one SIGTERM went out and the process was then seen gone; the job leaves no terminal file, and its files stay'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('signal_sent') is True:
        code = 0 if done.get('gone') is True else 7
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'signal_sent': done.get('signal_sent'), 'gone': done.get('gone'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('t7_stop_old', APPROVAL_LINE, HERE / 'remote_t7_stop_old.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)


def next_group(ev):
    """Each try has its own group: a refusal sends nothing, and another try is another approval."""
    base = Path(ev) / GATE.name
    used = sorted(int(p.name[4:]) for p in base.glob('try_[0-9][0-9]')) if base.is_dir() else []
    return 'try_%02d' % ((used[-1] if used else 0) + 1)


if __name__ == '__main__':
    evidence = HERE / 'evidence'
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(evidence), attempt_group=next_group(evidence)))
