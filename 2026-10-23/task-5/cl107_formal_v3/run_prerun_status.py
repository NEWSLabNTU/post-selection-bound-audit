# -*- coding: utf-8 -*-
"""CL107 part C, the prerun status runner: one read-only SSH per approval, each in its own read_NN group.  The remote file is
cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py byte for byte (as cl104_repack/run_repack_status.py): it reads the
job files of the prerun deploy dir and, under the prerun write domain, the result files of prerun/, each under a size cap, plus
ps of the job and of the ledger daemon.  Nothing is written on the server, nothing is signalled.
Its loop over run_ids also asks for <deploy_dir>/configs/prerun.json; that comes back 'absent' and means nothing.
r7: two phases, each its own approval line, stdin and read_NN groups: s01 (the first prerun, unchanged, stdin 05b3ba9f...) and
s02 (the second prerun's deploy dir and write domain).
argv: run_prerun_status.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the read came back whole (nothing about the job's result); 1 the SSH result is not clear; 2 argv; 3 local check;
4 attempt exists; 5 stopped at the local listing."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(1, str(T5 / 'cl104_repack'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_repack_status as R  # noqa: E402  (its judge and read-group rule, unchanged)

APPROVAL_LINE = '批准 CL107：重排后预跑作业状态读取'  # s01
EXPECTED_STDIN_SHA = '05b3ba9ffa36fac4fd75f670e31e12d802cbb913af45f1c908c60645f97d97d3'  # s01, used for read_01; unchanged
S02_APPROVAL_LINE = '批准 CL107：重排后预跑作业 s02 状态读取'
S02_STATUS_STDIN_SHA = '5ef16c6832233e8622749d4faff4f0b5f838ae469c67df8535ce1867d193b43f'  # written by set_prerun_sha.py
SSH_TIMEOUT_S = 300
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
DEPLOY_DIR = P + '/code/task_CL107_prerun_s01'  # as run_prerun_start.PATHS
WRITE_DOMAIN = P + '/runtime/task_CL107_prerun'
S02_DEPLOY_DIR = P + '/code/task_CL107_prerun_s02'  # as run_prerun_start.PATHS (r7)
S02_WRITE_DOMAIN = P + '/runtime/task_CL107_prerun_s02'
LEDGER_PID = R.LEDGER_PID
CAPS = {'file': 16 << 20, 'total': 64 << 20}
JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'terminal.json', 'stdout.txt', 'stderr.txt', 'identity.stdout', 'identity.stderr')
RECORD_NAMES = ('config_v3.json', 'frozen_summary.json', 'identity.json', 'throughput_w2.json', 'throughput_w4.json', 'workers_verdict.json')
REMOTE_REL = R.REMOTE_REL
BINDINGS = ((REMOTE_REL, '4d016635c2b1300cf7a0e6430c371f4b52c247261d4dfe1aff5d1aa6713b69e4'),
            ('cl104_repack/run_repack_status.py', '1c4cad5103dd3969af9caf3a45356ce39425c01cd7a957672349c8561d5f094e'),
            ('cl107_formal_v3/PROMPT_CL107_formal_v3_local.md', 'd51b3ac8f9f41e4c057e2822479eef43bade4af28c61de6355137a8d16c375b6'))


def make_payload(script_sha, gate='prerun_status', deploy_dir=DEPLOY_DIR, write_domain=WRITE_DOMAIN):
    return {'tool_version': C.TOOL_VERSION, 'gate': gate, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME,
            'python': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'remote_script_sha256': script_sha, 'deploy_dir': deploy_dir,
            'write_domain': write_domain, 'ledger_pid': LEDGER_PID, 'caps': dict(CAPS), 'job_files': list(JOB_FILES),
            'run_ids': ['prerun'], 'log_ids': [], 'record_names': list(RECORD_NAMES)}


def build(root, script_sha):
    return make_payload(script_sha), [], {}


def build_s02(root, script_sha):
    return make_payload(script_sha, 'prerun_status_s02', S02_DEPLOY_DIR, S02_WRITE_DOMAIN), [], {}


GATE = C.Gate('prerun_status', APPROVAL_LINE, C.T5 / REMOTE_REL, SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, R.ALLOWED, R.COUNTS, build, R.judge, BINDINGS, socket_send=False)
GATE_S02 = C.Gate('prerun_status_s02', S02_APPROVAL_LINE, C.T5 / REMOTE_REL, SSH_TIMEOUT_S, S02_STATUS_STDIN_SHA, R.ALLOWED, R.COUNTS, build_s02, R.judge, BINDINGS,
                  socket_send=False)
GATES = {g.approval_line: g for g in (GATE, GATE_S02)}

if __name__ == '__main__':
    g = GATES.get(sys.argv[1] if len(sys.argv) > 1 else None)
    if g is None:
        print('refused: argv[1] must be one of %s' % sorted(GATES))
        raise SystemExit(2)
    evidence = HERE / 'evidence'
    raise SystemExit(C.run_gate(g, sys.argv, ev_root=str(evidence), attempt_group=R.next_group(evidence, g.name)))
