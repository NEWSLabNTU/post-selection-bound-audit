"""CL v0.97 G3a runner: one SSH with one start and a bounded observation (approval note G3a/G3b items 1-3, 76a7d1be items 2-3).  Not to be called with --confirmed before G3a has its own approval.
argv: run_g3a_start.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit 0 means only that the start receipt was obtained: a stable identity or an exit record.  It says nothing about the acceptance; the result is read by G3b, separately approved.
Other exits: 2 argv; 3 local check, including G1 not recorded as deployed_ok; 4 attempt exists; 5 stopped at the local listing, no attempt dir; 6 the start check stopped it, nothing started;
7 start attempted, no usable receipt; 1 the SSH result is not clear: remote_completion_unknown, and the attempt counts as used, it cannot be started again.  Nothing here ever acts on the remote processes."""
import base64
import json
import sys

import runner_common_cl97 as C

APPROVAL_LINE = '批准 CL v0.97：G3a 残留验收启动'
EXPECTED_STDIN_SHA = 'f50b32615e3ec7644ac221f4ac4a08f729d82511f4f6b9ee59b83b815f1fdb16'
SSH_TIMEOUT_S = 7200  # approval note G3a/G3b item 1: includes the checks before the start, does not include waiting for the acceptance
ALLOWED = (("exec(compile(data, path, 'exec'), ns)", 1), ('os.mkdir(TOKEN_DIR)', 1), ('os.mkdir(LDIR)', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1),
           ("os.open(LDIR + '/wrapper.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(log_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'socket.socket(': 1, 'sqlite3.connect(': 1, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2}


def extend_payload(payload, cand, cand_raw, script_sha):
    wrapper = C.WRAPPER_SCRIPT.read_bytes()
    problems = C.token_scan(wrapper.decode('utf-8'), WRAPPER_ALLOWED, WRAPPER_COUNTS, sql_statements=0, socket_send=False)['problems']
    if problems:
        raise ValueError('wrapper token scan: %s' % problems)
    payload.update(gate='g3a', remote_script_sha256=script_sha, driver_subcommand=C.DRIVER_SUBCOMMAND, driver_argv=C.driver_argv(cand, cand_raw),
                   launcher={'dir_name': C.LAUNCHER_DIR_NAME, 'wrapper_b64': base64.b64encode(wrapper).decode('ascii'), 'wrapper_sha256': C.sha(wrapper), 'observe_seconds': C.OBSERVE_SECONDS, 'observe_step_seconds': C.OBSERVE_STEP_SECONDS})


WRAPPER_ALLOWED = (("os.open(ldir + '/driver.stdout.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(ldir + '/driver.stderr.log', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)', 1),
                   ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.close(fd)', 1), ('os.close(out)', 1), ('os.close(err)', 1))
WRAPPER_COUNTS = {'subprocess.Popen(': 1, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 1, 'close_fds=True': 1}


def prerequisite(ev):
    """The G1 record: the deployed file is what G3a starts on.  The user's review of the G1 report is an approval, not something this file can check."""
    path = ev / 'g1' / 'attempt_01' / 'G1_JUDGEMENT.json'
    try:
        ok = json.loads(path.read_bytes().decode('utf-8')).get('deployed_ok') is True
    except (OSError, ValueError):
        return {'g1_judgement': str(path), 'problems': ['G1 judgement missing or unreadable: %s' % path]}
    return {'g1_judgement': str(path), 'deployed_ok': ok, 'problems': [] if ok else ['G1 judgement does not record deployed_ok']}


def judge(rows, payload, result, ev, adir):
    decision = C.one(rows, 'start_decision')
    attempt = C.one(rows, 'start_attempt')
    started = C.one(rows, 'wrapper_started')
    failed = C.one(rows, 'start_failed')
    receipt = C.one(rows, 'start_receipt')
    done = result.get('done') or {}
    used = bool(attempt) or bool(started) or result['remote_completion_unknown']
    verdict = {'gate': 'g3a', 'three_columns': {k: decision.get(k) for k in ('tool_original', 'named_exception_evaluation', 'allowed_to_continue')}, 'own_session_sshd_gaps': decision.get('own_session_sshd_gaps'),
               'own_session_sshd_gap_accepted': decision.get('own_session_sshd_gap_accepted'), 'partial_margin_bytes': decision.get('partial_margin_bytes'), 'four_gates_inputs': decision.get('four_gates_inputs'),
               'criteria': decision.get('criteria'), 'start_attempt': attempt, 'wrapper_started': started, 'start_failed': failed, 'start_receipt': receipt, 'attempt_counts_as_used': used,
               'remote_completion_unknown': result['remote_completion_unknown'], 'scope': 'a start receipt; not the acceptance result, not four gates passing, exit 0 of this tool is only that the receipt was obtained'}
    kind = receipt.get('receipt_kind')
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('launched') is True and kind in ('exit_record_obtained', 'stable_identity_no_exit_record_yet'):
        code = 0
    elif used:
        code = 7
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'launched': done.get('launched'), 'attempt_counts_as_used': used, 'receipt_kind': kind, 'reason': done.get('reason'),
                          'driver': receipt.get('driver'), 'wrapper': receipt.get('wrapper'), 'launcher_dir': receipt.get('launcher_dir')}
    return verdict, code


GATE = C.Gate('g3a', APPROVAL_LINE, C.HERE / 'remote_g3a_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, extend_payload, judge, prerequisite)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv))
