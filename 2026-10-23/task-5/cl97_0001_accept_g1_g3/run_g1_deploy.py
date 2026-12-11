"""CL v0.97 G1 runner: one SSH that deploys one config file, exclusively (plan v3 section 3.1, approval note 76a7d1be item 5, prompt section 2).  Not to be called with
--confirmed before G1 has its own approval.  argv: run_g1_deploy.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 deployed, every check after the write held and load_config returned 0; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing, no attempt dir; 1 the SSH result is not
clear (remote_completion_unknown); 6 a check before the write stopped it, nothing written; 7 write or check after it failed, the file stays as it is; 8 deployed, load_config failed."""
import base64
import sys

import runner_common_cl97 as C

APPROVAL_LINE = '批准 CL v0.97：G1 配置部署'
EXPECTED_STDIN_SHA = '00ed65db45a1992256659b0deb85ebeb4d3cfb4736e2cc11e455d9985c2e850d'
SSH_TIMEOUT_S = 1800  # a limit on the wait, not a forecast; proposed in G1_EXECUTION_REQUEST_DRAFT.md
ALLOWED = (('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, 0o444)', 1), ('os.close(fd)', 1), ('import serial_driver as S', 1))
COUNTS = {'subprocess.Popen(': 2, 'socket.socket(': 1, 'sqlite3.connect(': 1}


def extend_payload(payload, cand, cand_raw, script_sha):
    payload.update(config_b64=base64.b64encode(cand_raw).decode('ascii'), remote_script_sha256=script_sha, gate='g1')


def judge(rows, payload, result, ev, adir):
    decision = C.one(rows, 'write_decision')
    write = C.one(rows, 'write')
    after = C.one(rows, 'after_write_summary')
    target = C.one(rows, 'after_write', 'target')
    load = C.one(rows, 'load_config', 'deployed_path')
    done = result.get('done') or {}
    verdict = {'gate': 'g1', 'three_columns': {k: decision.get(k) for k in ('tool_original', 'named_exception_evaluation', 'allowed_to_continue')}, 'own_session_sshd_gaps': decision.get('own_session_sshd_gaps'),
               'own_session_sshd_gap_accepted': decision.get('own_session_sshd_gap_accepted'), 'write': write, 'after_write_target': target, 'after_write_summary': after, 'load_config': load, 'deployed': done.get('deployed'),
               'remote_completion_unknown': result['remote_completion_unknown'], 'scope': 'a config deployment; not an acceptance'}
    verdict['deployed_ok'] = result['exit_code'] == 0 and not result['remote_completion_unknown'] and done.get('deployed') is True and after.get('target_ok') is True and all(after.get(k) is True for k in ('code_listing_unchanged', 'code_sha_mode_unchanged', 'out_tree_unchanged')) and load.get('returncode') == 0
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('deployed') is True:
        code = 0 if verdict['deployed_ok'] else 8
    elif decision.get('allowed_to_continue') is False:
        code = 6
    else:
        code = 7
    verdict['summary'] = {'exit': code, 'deployed': done.get('deployed'), 'deployed_ok': verdict['deployed_ok'], 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('g1', APPROVAL_LINE, C.HERE / 'remote_g1_deploy.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, extend_payload, judge)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv))
