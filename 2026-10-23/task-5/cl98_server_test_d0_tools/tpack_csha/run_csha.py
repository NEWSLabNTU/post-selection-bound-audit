# -*- coding: utf-8 -*-
"""CL v0.98 CSHA, the start runner: one SSH that checks, deploys, starts the detached job and ends.  Not approved: only the local listing (no --confirmed) is approved by APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md; the server step needs its own approval.
argv: run_csha.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own, which says nothing about any digest; 6 no job was started; 1 the SSH result is not clear; 2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing.
An unclear result never leads to a second start: the attempt directory stays, this runner refuses to go past it, and the server refuses an existing deploy directory."""
import base64
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import runner_common_cl98 as C  # noqa: E402

APPROVAL_LINE = '批准 CL v0.98：CSHA 脱离作业启动'
EXPECTED_STDIN_SHA = 'c9646c9c2bfeefd1957edc1055897055d2d4cd5b49afbdcffb976296b62b5d18'
SSH_TIMEOUT_S = 900  # prompt section 4: a limit on the wait of the start SSH, not a forecast
JOB_LIMIT_S = 86400  # prompt section 4: the job's own limit, counted from its start; a status read has its own, see the application
SETTLE_S = 3
TOOL_REL = 'cl98_server_test_d0_tools/tpack_csha'
PLAN = 'plan_2026-10-31_first_training'
AUDIT_REL = PLAN + '/count_audit/BATCH_COUNT_AUDIT_v1_1.md'
AUDIT_SHA = 'e99ca3d41c5175becd71dda648f3c8a88c1c33ccfb65d3bf8d97c6419c0c722d'
SUPPLEMENT_REL = PLAN + '/count_audit/batch_identity_supplement.json'
RECEIPT_COPIES = 'cl98_server_test_d0_tools/evidence/t0t1/attempt_01/files/receipts/BATCH_RECEIPT_%s.json'
POLLS = {'0003': ('cl88_1_c2r_tools/evidence/polls/poll_006.json', '2a39a313ec5067179f8e15ebf785fe7da85c17fa08075e8808f44dfe7b7f4760'),
         '0004': ('cl88_1_c2r_tools/evidence/polls/poll_009.json', '35ce0ce1ebc4f5222a5918eb28560fbd718f6b363a950fc37ce66902292c4592'),
         '0005': ('cl88_1_c2r_tools/evidence/polls/poll_011.json', '1703613d4ed13810054c4efea9cd1bf8a6433bd975a58e0ad26661b35e1d7a7e'),
         '0002': ('cl83_4_c2_tools/evidence/polls/poll_003.json', '743e1be3644358c4b073117d7829d37219d03a9910c6603c80da16d115d4da89')}
BINDINGS = (
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md', '7e6b8e7512294eccdf3a0cdb1fa25a64653f3a579ab83329876b43785c31e6f1'),
    (PLAN + '/RULINGS_2026-11-02_1034_dual_dev_approval.md', '0b90fcd50550e4e262abc4b0b28f5ac5a0b7d9ddc1e89da98b0263258b20bf36'),
    (PLAN + '/PROMPT_CL_v0_98_CSHA_detached_local_DRAFT.md', 'a20506fee57a48a9af05838c5bffd0b57320a8b51dec140b7024e2ec1764ce79'),
    (AUDIT_REL, AUDIT_SHA),
    (SUPPLEMENT_REL, 'fba66df105b2a7753095ad4a0d61d8120f785647ad8ec0c7223a4afa07d10b33'))
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'deploy_dir': P + '/code/task_CL98_csha_v1', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'h5_root': P + '/data/h5/', 'receipt_root': P + '/runtime/task_CL75_h5_serial/'}
LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
REGISTERED_TOTAL = 394948458016  # the ruling's figure; the table in ① v1.1 must add up to it, nothing here replaces the table
EXPECTED_TARGETS = 32
FOUR_TB_FLOOR = 4000000000000  # the ledger's floor, entry_budget.py line 24
MIB = 1 << 20
FILE_WRITE_LIMIT = 4 * MIB  # kernel limit on any file the job process writes: rows, stderr, results, terminal
WRITE_LIMITS = {'deploy_bytes': 1 * MIB, 'identity_bytes': 128 * 1024, 'job_files': 4, 'job_file_bytes': FILE_WRITE_LIMIT}
WRITE_CEILING = WRITE_LIMITS['deploy_bytes'] + WRITE_LIMITS['identity_bytes'] + WRITE_LIMITS['job_files'] * FILE_WRITE_LIMIT  # 16 MiB of job files, prompt section 4, plus what the start itself writes
CAPS = {'other': 2 * MIB, 'receipt': 1 * MIB, 'receipts_total': 16 * MIB}
PROGRESS_BYTES = 16 << 30
LABEL = '本次当前读取的登记值'
ALLOWED = (('listed = sorted(os.listdir(directory))', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1), ("os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ("os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ('os.mkdir(DDIR, 0o755)', 1), ('os.mkdir(JOB_DIR, 0o755)', 1), ('os.write(fd, data[done:])', 1), ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 1, '.sendall(': 1, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0}
JOB_ALLOWED = (("os.open(DDIR + '/job/terminal.json', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)", 1), ("os.open(DDIR + '/job/results.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_APPEND, 0o644)", 1), ('os.write(fd, data[done:])', 2), ('os.fsync(fd)', 2), ('os.close(fd)', 1), ('os.close(results)', 1))
JOB_COUNTS = {'subprocess': 0, 'socket': 0, 'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 0, "open(path, 'rb', buffering=0)": 1}


class AuditProblem(ValueError):
    pass


def to_int(text):
    return int(text.replace(',', ''))


def table_rows(text, heading):
    """The data rows of the one table under a heading, as lists of cells."""
    if text.count(heading) != 1:
        raise AuditProblem('%d headings %r' % (text.count(heading), heading))
    out, seen = [], False
    for line in text.split(heading, 1)[1].splitlines():
        if line.startswith('|'):
            seen = True
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if not set(''.join(cells)) <= set('-: '):
                out.append(cells)
        elif seen:
            break
    return out[1:]


def read_audit(data):
    """The one read set, out of the bound ① v1.1 and nowhere else: 32 exact paths and sizes, each root with its token.  Anything unlike the registered shape stops here, before a payload exists."""
    text = data.decode('utf-8')
    targets = [{'path': r[1], 'size': to_int(r[2])} for r in table_rows(text, '## 现算目标')]
    if [r[0] for r in table_rows(text, '## 现算目标')] != [str(i) for i in range(1, EXPECTED_TARGETS + 1)]:
        raise AuditProblem('the target table is not numbered 1 to %d' % EXPECTED_TARGETS)
    if len({t['path'] for t in targets}) != EXPECTED_TARGETS:
        raise AuditProblem('a target repeats')
    if sum(t['size'] for t in targets) != REGISTERED_TOTAL:
        raise AuditProblem('the targets add up to %d, registered %d' % (sum(t['size'] for t in targets), REGISTERED_TOTAL))
    identity = {}
    for r in table_rows(text, '## 逐批采纳身份'):
        if r[6].startswith('是'):
            identity[r[0]] = {'batch': r[0], 'root': r[1], 'token': r[2], 'receipt_ref': r[3], 'h5_bytes': to_int(r[4]), 'provenance_bytes': to_int(r[5])}
    if len(identity) != 16:
        raise AuditProblem('%d batches in the hash set' % len(identity))
    wanted = []
    for batch, row in sorted(identity.items()):
        wanted += [{'path': row['root'] + '/0.h5', 'size': row['h5_bytes']}, {'path': row['root'] + '/provenance.jsonl', 'size': row['provenance_bytes']}]
    if wanted != targets:
        raise AuditProblem('the target table and the batch table differ')
    r2 = identity['0003']['root']
    if not r2.endswith('-0003-autobot-full-r2') or any('-0003-autobot-full/' in t['path'] for t in targets):
        raise AuditProblem('batch 0003 is not locked to its adopted r2 root')
    return targets, identity


def receipt_sha(row):
    found = re.findall(r'\b[0-9a-f]{64}\b', row['receipt_ref'])
    if len(found) != 1:
        raise AuditProblem('batch %s: %d receipt SHAs in the table' % (row['batch'], len(found)))
    return found[0]


def receipt_list(identity, root, paths=None):
    """The small read list: one receipt per batch, its server path from the bound local record that names it, its SHA from ① v1.1."""
    paths = paths or PATHS
    out = []
    for batch, row in sorted(identity.items()):
        want = receipt_sha(row)
        if batch in POLLS:
            rel, poll_sha = POLLS[batch]
            data = (root / rel).read_bytes()
            if C.sha(data) != poll_sha:
                raise AuditProblem('%s differs from its registered SHA' % rel)
            hits = sorted(set(re.findall(r'/mnt/disk1/[^"\\]*/train-s02-batch-%s/run-\d+/BATCH_RECEIPT\.json' % batch, data.decode('utf-8'))))
            if len(hits) != 1:
                raise AuditProblem('batch %s: %d receipt paths in %s' % (batch, len(hits), rel))
            path = hits[0]
        else:
            data = (root / (RECEIPT_COPIES % batch)).read_bytes()
            if C.sha(data) != want:
                raise AuditProblem('the local copy of receipt %s differs from ① v1.1' % batch)
            path = paths['receipt_root'] + 'train-s02-batch-%s/%s/BATCH_RECEIPT.json' % (batch, json.loads(data.decode('utf-8'))['serial']['run_tag'])
        out.append({'batch': batch, 'path': path, 'sha256': want})
    return out


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def job_payload(paths, targets, limit_s=JOB_LIMIT_S, file_limit=FILE_WRITE_LIMIT, progress=PROGRESS_BYTES):
    """All the job reads besides its job file: a file of its own on the server, bound by SHA in the start payload and again when the job starts."""
    return {'schema': 'cl98-csha-job-payload-v1', 'deploy_dir': paths['deploy_dir'], 'targets': list(targets), 'total_read_limit_bytes': sum(t['size'] for t in targets), 'limit_s': limit_s, 'file_write_limit_bytes': file_limit, 'progress_bytes': progress, 'label': LABEL}


def make_payload(paths, targets, roots, receipts, script_sha, job_script, account=C.ACCOUNT, hostname=C.HOSTNAME, logind=None, settle_s=SETTLE_S, limit_s=JOB_LIMIT_S, file_limit=FILE_WRITE_LIMIT, progress=PROGRESS_BYTES, floor=FOUR_TB_FLOOR):
    job_bytes = json_bytes(job_payload(paths, targets, limit_s, file_limit, progress))
    files = {'job_csha.py': file_spec(job_script), 'job_payload.json': file_spec(job_bytes)}
    return {'tool_version': C.TOOL_VERSION, 'gate': 'csha', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': files},
            'ledger': {'socket': paths['socket'], 'floor_bytes': floor, 'write_ceiling_bytes': WRITE_CEILING}, 'caps': dict(CAPS), 'logind': dict(logind or LOGIND), 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes), 'targets': list(targets),
            'roots': [{'batch': r['batch'], 'root': r['root'], 'token': r['token'], 'ledger_state': 'COMMITTED'} for _b, r in sorted(roots.items())], 'receipts': list(receipts)}


def binding_checks(root):
    problems = []
    job = (root / TOOL_REL / 'job_csha.py').read_bytes().decode('utf-8')
    scan = C.token_scan(job, JOB_ALLOWED, JOB_COUNTS, sql_statements=0, socket_send=False)
    problems += ['job script: %r' % (p,) for p in scan['problems']]
    problems += ['job script: identity written: %s' % h for h in C.identity_scan(job)]
    if (SSH_TIMEOUT_S, JOB_LIMIT_S, FILE_WRITE_LIMIT * WRITE_LIMITS['job_files']) != (900, 86400, 16 * MIB):
        problems.append('a value differs from the prompt section 4')
    return problems, {'job_token_scan': scan, 'write_ceiling_bytes': WRITE_CEILING}


def build_payload(root, script_sha):
    problems, extra = binding_checks(root)
    targets, identity = read_audit((root / AUDIT_REL).read_bytes())
    receipts = receipt_list(identity, root)
    extra.update(targets=len(targets), registered_total_bytes=sum(t['size'] for t in targets), receipts=len(receipts))
    return make_payload(PATHS, targets, identity, receipts, script_sha, (root / TOOL_REL / 'job_csha.py').read_bytes()), problems, extra


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': 'csha', 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'), 'precheck': [r for r in rows if r.get('section') == 'precheck'], 'receipts': [r for r in rows if r.get('section') == 'receipt'], 'logind': C.one(rows, 'logind'),
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'), 'scope': 'whether a job was started: no digest, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('csha', APPROVAL_LINE, HERE / 'remote_csha_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
