# -*- coding: utf-8 -*-
"""CL v0.98 CSHA local tests: the read set out of the bound table, the runner's fixed order, the token scan, the values.  No network: the SSH and the scan are stand-ins.  Run from anywhere: python -B tests/test_run_csha.py <out-json>"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(os.environ.get('CL98_CSHA_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_csha as R  # noqa: E402
import run_csha_status as S  # noqa: E402

C.T5 = T5
CHECKS = []
AUDIT = (T5 / R.AUDIT_REL).read_bytes()
LINE_R2 = 'train-s02-batch-0003-autobot-full-r2'


def check(name, ok, detail=None):
    CHECKS.append({'name': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


def refused(name, data, part=''):
    try:
        R.read_audit(data)
    except (R.AuditProblem, ValueError, KeyError, IndexError) as exc:
        check('audit refused: %s' % name, part in str(exc), exc)
        return
    check('audit refused: %s' % name, False, 'accepted')


def text_with(old, new, count=1):
    text = AUDIT.decode('utf-8')
    assert old in text, old
    return text.replace(old, new, count).encode('utf-8')


SIZES = [8641325, 18721385, 18037405, 16309683, 17927221, 22365981, 18901288, 15399640, 17435459, 18182277, 16350136, 17121032, 16173679, 17194026, 23118788, 13875348, 23470167, 19864008, 19038602, 19049991]


def size_refused(name, rel, change, part):
    """A private copy of the bound inputs with one record changed: the read set is refused, and the change shows why."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        rels = [R.AUDIT_REL] + [v[0] for v in R.POLLS.values()] + [v[0] for v in R.SIZE_SOURCES.values()] + [R.RECEIPT_COPIES % ('%04d' % i) for i in range(9, 21)]
        for x in rels:
            (root / x).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(T5 / x, root / x)
        change(root / rel)
        try:
            R.read_set(root)
            check('sizes refused: %s' % name, False, 'accepted')
        except (R.AuditProblem, ValueError, KeyError) as exc:
            check('sizes refused: %s' % name, part in str(exc), exc)


def g_sources():
    def touch(path):
        path.write_bytes(path.read_bytes() + b' ')
    size_refused('a poll differs', R.POLLS['0002'][0], touch, 'differs')
    for batch in ('0001', '0006', '0007', '0008'):
        size_refused('the record of %s differs' % batch, R.SIZE_SOURCES[batch][0], touch, 'differs')
    size_refused('a receipt copy differs', R.RECEIPT_COPIES % '0015', touch, 'differs')
    def old_root_of_0006(path):
        path.write_bytes(path.read_bytes().decode('utf-8').replace('train-s02-batch-0006-autobot-full-r2', 'train-s02-batch-0006-autobot-full').encode('utf-8'))
    size_refused('0006 off its r2 root in the table', R.AUDIT_REL, old_root_of_0006, 'r2')
    kept = R.poll_size
    R.poll_size = lambda *a: (1, 'x')
    try:
        R.file_list_size(T5, '0001', R.P + '/data/h5/train-s02-batch-0001-autobot-full', {})
        check('0001: acceptance listing and poll differ', False, 'accepted')
    except R.AuditProblem as exc:
        check('0001: acceptance listing and poll differ', 'in the poll' in str(exc), exc)
    R.poll_size = kept
    old = R.FILE_LIST_TOTAL
    R.FILE_LIST_TOTAL = old + 1
    try:
        R.read_set(T5)
        check('sizes refused: the total', False, 'accepted')
    except R.AuditProblem as exc:
        check('sizes refused: the total', 'add up' in str(exc), exc)
    R.FILE_LIST_TOTAL = old
    check('names: only exactly file_list.pkl', R.sizes_named({'a': {'file_list.pkl': 5, 'x/file_list.pkl': 6}, 'b': [['file_list.pkl', 5], ['0.h5', 9]], 'file_list': {'path': 'p'}}) == {5}, 'other')
    check('names: two sizes are refused', R.sizes_named({'a': {'file_list.pkl': 5}, 'b': ['file_list.pkl', 6]}) == {5, 6}, 'other')
    try:
        R.one_size({5, 6}, 'x')
        check('two sizes refused', False, 'accepted')
    except R.AuditProblem:
        check('two sizes refused', True)
    try:
        R.poll_size(T5, '0002', 'train-s02-batch-0002-autobot-full', 1)
        check('a poll with another final 0.h5 refused', False, 'accepted')
    except R.AuditProblem as exc:
        check('a poll with another final 0.h5 refused', 'not the final' in str(exc), exc)
    try:
        R.poll_size(T5, '0003', 'train-s02-batch-0003-autobot-full-r9', None)
        check('a root the poll does not list refused', False, 'accepted')
    except R.AuditProblem as exc:
        check('a root the poll does not list refused', 'no file_list' in str(exc), exc)


def g_audit():
    targets, identity = R.read_audit(AUDIT)
    check('32 targets', len(targets) == 32, len(targets))
    check('registered total', sum(t['size'] for t in targets) == 394948458016, sum(t['size'] for t in targets))
    check('16 batches', sorted(identity) == ['0002', '0003', '0004', '0005'] + ['%04d' % i for i in range(9, 21)], sorted(identity))
    check('each batch has its two files', all(t['path'].endswith(('/0.h5', '/provenance.jsonl')) for t in targets), targets[:2])
    check('0003 is r2', all(LINE_R2 in t['path'] for t in targets if '-batch-0003-' in t['path']) and len([t for t in targets if '-batch-0003-' in t['path']]) == 2, targets)
    check('the old root is on no list', not any('-0003-autobot-full/' in t['path'] for t in targets), 'found')
    check('the batches already registered are not read', not any('-batch-%s-' % b in t['path'] for t in targets for b in ('0001', '0006', '0007', '0008')), 'found')
    payload, problems, extra = R.build_payload(T5, 'x' * 64)
    check('the payload builds', not problems, problems)
    check('payload targets: the table, then the file lists', payload['targets'][:32] == targets and len(payload['targets']) == 52, len(payload['targets']))
    lists = payload['targets'][32:]
    check('20 file lists, in batch order, one per adopted root', [t['path'].rsplit('/', 2)[1][:20] for t in lists] == ['train-s02-batch-%04d' % i for i in range(1, 21)] and all(t['path'].endswith('/file_list.pkl') for t in lists), lists[:2])
    check('the r2 roots for 0003 and 0006', lists[2]['path'].endswith('-0003-autobot-full-r2/file_list.pkl') and lists[5]['path'].endswith('-0006-autobot-full-r2/file_list.pkl'), lists[2])
    check('the old roots are on no list', not any(t['path'].endswith(('-0003-autobot-full/file_list.pkl', '-0006-autobot-full/file_list.pkl', '-0003-autobot-full/0.h5')) for t in payload['targets']), 'found')
    check('the registered sizes', {t['path'].rsplit('/', 2)[1][:20]: t['size'] for t in lists} == dict(zip(['train-s02-batch-%04d' % i for i in range(1, 21)], SIZES)), [t['size'] for t in lists])
    check('no file list is on the small read list of the start', not any('file_list' in r['path'] for r in payload['receipts']), payload['receipts'])
    check('every size has its record', len(R.read_set(T5)[2]) == 20 and all(v['size_source'] for v in R.read_set(T5)[2].values()), 'missing')
    g_sources()
    job = json.loads(__import__('base64').b64decode(payload['deploy']['files']['job_payload.json']['b64']))
    check('read limit is the registered total, no margin', job['total_read_limit_bytes'] == 394948458016 + sum(SIZES) == R.REGISTERED_TOTAL + R.FILE_LIST_TOTAL, job['total_read_limit_bytes'])
    check('each read limit is its registered size', job['targets'] == payload['targets'], 'differs')
    check('receipts: 16, one per batch', [r['batch'] for r in payload['receipts']] == sorted(identity), payload['receipts'])
    check('receipt of 0002 is the one the ruling names', [r['sha256'] for r in payload['receipts'] if r['batch'] == '0002'] == ['c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2'], payload['receipts'][0])
    check('the receipts are not in the read set of the job', not any('BATCH_RECEIPT' in t['path'] for t in job['targets']), 'found')
    check('every root is expected COMMITTED', all(r['ledger_state'] == 'COMMITTED' for r in payload['roots']), payload['roots'])
    check('job limit and write limit are in the payload', job['limit_s'] == 86400 and job['file_write_limit_bytes'] == 4 << 20, job)
    check('the label is the ruled one', job['label'] == '本次当前读取的登记值', job['label'])
    refused('total differs', text_with('| 25,517,982,268 | 轮询', '| 25,517,982,269 | 轮询'), 'add up')
    refused('a row less', text_with('| 32 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full/provenance.jsonl | 14,604,080 | 本地回执副本 product_checks.sizes |\n', ''), 'numbered')
    refused('old root of 0003 in the target table', text_with('| 3 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2/0.h5', '| 3 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full/0.h5'), 'differ')
    both = text_with('| 3 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2/0.h5', '| 3 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full/0.h5').decode('utf-8')
    both = both.replace('| 4 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2/provenance.jsonl', '| 4 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full/provenance.jsonl').replace('| 0003 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2 |', '| 0003 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full |')
    refused('both tables on the old root of 0003', both.encode('utf-8'), 'r2')
    refused('a repeated target', text_with('| 2 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full/provenance.jsonl', '| 2 | /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full/0.h5'), 'repeats')
    refused('a size differs between the tables', text_with('| 25,517,982,268 | 17,274,475 | 是 |', '| 25,517,982,267 | 17,274,475 | 是 |'), 'differ')
    refused('a batch more in the set', text_with('| —（内容 SHA 已登记批次） | — | 否', '| 1 | 1 | 是', 1), 'hash set')
    refused('no heading', AUDIT.decode('utf-8').replace('## 现算目标', '## 其他').encode('utf-8'), 'heading')
    a, b = dict(R.read_audit(AUDIT)[1]), None
    row = dict(a['0009'], receipt_ref='两个 %s %s' % ('a' * 64, 'b' * 64))
    try:
        R.receipt_sha(row)
        check('two receipt SHAs refused', False, 'accepted')
    except R.AuditProblem:
        check('two receipt SHAs refused', True)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        rel = R.RECEIPT_COPIES % '0009'
        (root / rel).parent.mkdir(parents=True)
        (root / rel).write_bytes(b'{}')
        try:
            R.receipt_list({'0009': a['0009']}, root)
            check('a changed receipt copy refused', False, 'accepted')
        except R.AuditProblem as exc:
            check('a changed receipt copy refused', 'differs' in str(exc), exc)
        rel = R.POLLS['0002'][0]
        (root / rel).parent.mkdir(parents=True)
        (root / rel).write_bytes(b'{}')
        try:
            R.receipt_list({'0002': a['0002']}, root)
            check('a changed poll refused', False, 'accepted')
        except R.AuditProblem as exc:
            check('a changed poll refused', 'differs' in str(exc), exc)


class Done:
    def __init__(self, rc=0, out=b'', err=b''):
        self.returncode, self.stdout, self.stderr = rc, out, err


CLEAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}


def run(gate, argv_rest, ev, ssh=None, scan=None, which=C.SSH_EXE, sha=None, group=None):
    prep = C.prepare(gate, T5)
    calls = []

    def fake(cmd, **kw):
        calls.append(cmd)
        if ssh is None:
            raise AssertionError('no SSH in this case')
        return ssh(cmd, **kw)
    code = C.run_gate(gate, ['x', gate.approval_line] + argv_rest if argv_rest != 'noline' else ['x', 'other line'], ev_root=str(ev), ssh=fake, scanner=lambda: scan or CLEAN, which=lambda _: which, root=T5, expected_sha=sha or prep[3], attempt_group=group)
    return code, calls, prep


def g_runner():
    for gate, name in ((R.GATE, 'start'), (S.GATE, 'status')):
        with tempfile.TemporaryDirectory() as tmp:
            ev = Path(tmp) / 'evidence'
            code, calls, prep = run(gate, 'noline', ev)
            check('%s: a wrong line is exit 2' % name, code == 2 and not calls, code)
            check('%s: prepare clean' % name, not prep[0], prep[0])
            code, calls, _ = run(gate, ['--confirmed'], ev)
            check('%s: --confirmed without words is exit 2' % name, code == 2 and not calls, code)
            code, calls, _ = run(gate, [], ev)
            check('%s: the listing stops with exit 5, no SSH' % name, code == 5 and not calls, code)
            check('%s: the listing makes no attempt' % name, not list(ev.rglob('attempt_*')), list(ev.rglob('attempt_*')))
            code, calls, _ = run(gate, [], ev, sha='0' * 64)
            check('%s: another stdin SHA is exit 3' % name, code == 3 and not calls, code)
            bad = dict(CLEAN, vpn=[{'Name': C.VPN_NAME, 'ConnectionStatus': 'Disconnected'}])
            code, calls, _ = run(gate, ['--confirmed', 'yes'], ev, scan=bad)
            check('%s: VPN down stops with exit 5, no SSH' % name, code == 5 and not calls, code)
            busy = dict(CLEAN, tcp_to_server=[{'RemotePort': 22}])
            code, calls, _ = run(gate, ['--confirmed', 'yes'], ev, scan=busy)
            check('%s: another connection stops with exit 5, no SSH' % name, code == 5 and not calls, code)
            code, calls, _ = run(gate, ['--confirmed', 'yes'], ev, which=r'C:\Other\ssh.exe')
            check('%s: another ssh stops with exit 5, no SSH' % name, code == 5 and not calls, code)
    wrong = C.Gate('x', 'l', R.GATE.remote_script, 900, 'y', R.ALLOWED, R.COUNTS, R.build_payload, R.judge, ((R.AUDIT_REL, '0' * 64),), socket_send=True)
    check('a binding that differs is a problem', C.prepare(wrong, T5)[0], 'no problem')

    def started(cmd, **kw):
        return Done(0, (json.dumps({'section': 'job_started', 'pid': 1}) + '\n' + json.dumps({'section': 'done', 'reached': 'start', 'started': True}) + '\n').encode())
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp) / 'evidence'
        code, calls, prep = run(R.GATE, ['--confirmed', '批准的原话'], ev, ssh=started)
        check('start: exit 0 when the job runs', code == 0 and len(calls) == 1, code)
        adir = ev / 'csha' / 'attempt_01'
        saved = json.loads((adir / 'PAYLOAD.json').read_text(encoding='utf-8'))
        check('start: the words of the approval are saved', saved['confirmation_verbatim'] == '批准的原话', saved['confirmation_verbatim'])
        check('start: no payload bytes in the record', not any('b64' in spec for spec in saved['payload_fields']['deploy']['files'].values()), 'b64 kept')
        code2, calls2, _ = run(R.GATE, ['--confirmed', '再来一次'], ev, ssh=started)
        check('start: an attempt that exists is exit 4, no second SSH', code2 == 4 and not calls2, code2)

    def timed_out(cmd, **kw):
        raise subprocess.TimeoutExpired(cmd, kw.get('timeout'))
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp) / 'evidence'
        code, calls, _ = run(R.GATE, ['--confirmed', 'yes'], ev, ssh=timed_out)
        check('timeout: unknown, exit 1, one try', code == 1 and len(calls) == 1, code)
        check('timeout: recorded as unknown', json.loads((ev / 'csha' / 'attempt_01' / 'SSH_EXIT.json').read_text(encoding='utf-8'))['remote_completion_unknown'] is True, 'not recorded')
        code, calls, _ = run(R.GATE, ['--confirmed', 'yes'], ev, ssh=started)
        check('timeout: no second start from an unknown state', code == 4 and not calls, code)
    for label, reply, want in (('255 with no output', Done(255), 1), ('no done row', Done(0, b'{"section":"x"}\n'), 1), ('refused', Done(0, (json.dumps({'section': 'done', 'reached': 'precheck', 'started': False, 'reason': 'x'}) + '\n').encode()), 6)):
        with tempfile.TemporaryDirectory() as tmp:
            ev = Path(tmp) / 'evidence'
            code, calls, _ = run(R.GATE, ['--confirmed', 'yes'], ev, ssh=lambda c, r=reply, **kw: r)
            check('start: %s is exit %d' % (label, want), code == want and len(calls) == 1, code)
    # status: each approval its own read group; old groups stay
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp) / 'evidence'
        (ev / 'csha_status' / 'read_01' / 'attempt_01').mkdir(parents=True)
        check('status: the next group', S.next_group.__call__(ev) == 'read_02', S.next_group(ev))
        check('status: an empty base', S.next_group(Path(tmp) / 'none') == 'read_01', S.next_group(Path(tmp) / 'none'))
        reply = (json.dumps({'section': 'ps', 'who': 'job', 'running': True}) + '\n' + json.dumps({'section': 'done', 'all_read': True}) + '\n').encode()
        code, calls, _ = run(S.GATE, ['--confirmed', 'yes'], ev, ssh=lambda c, **kw: Done(0, reply), group='read_02')
        check('status: RUNNING is exit 0, one SSH', code == 0 and len(calls) == 1, code)
        verdict = json.loads((ev / 'csha_status' / 'read_02' / 'attempt_01' / 'CSHA_STATUS_JUDGEMENT.json').read_text(encoding='utf-8'))
        check('status: the verdict says not passed', verdict['summary']['group_passed'] is False and verdict['job_state'] == 'RUNNING', verdict['summary'])


def g_scan():
    job = (HERE / 'job_csha.py').read_bytes().decode('utf-8')
    start = (HERE / 'remote_csha_start.py').read_bytes().decode('utf-8')
    check('job: no process start, socket, sleep or signal', not any(t in job for t in ('subprocess', 'socket', 'time.sleep', 'os.kill')), 'found')
    check('job: one source read, read only, no buffer', job.count("open(path, 'rb', buffering=0)") == 1, job.count("open(path, 'rb', buffering=0)"))
    check('job: no paths written in', not C.identity_scan(job), C.identity_scan(job))
    check('start: no paths written in', not C.identity_scan(start), C.identity_scan(start))
    check('start: the target is never opened', 'check_targets' in start and "open(target" not in start, 'opened')
    check('status: the remote file is the T7 one, unchanged', C.sha((T5 / S.REMOTE_REL).read_bytes()) == dict(S.BINDINGS)[S.REMOTE_REL], 'differs')
    problems, extra = R.binding_checks(T5)
    check('job token scan clean', not problems, problems)
    check('write ceiling', R.WRITE_CEILING == (1 << 20) + 128 * 1024 + 16 * (1 << 20), R.WRITE_CEILING)
    check('values from the prompt', (R.SSH_TIMEOUT_S, R.JOB_LIMIT_S, S.SSH_TIMEOUT_S) == (900, 86400, 900), 'differs')
    check('lines', R.APPROVAL_LINE == '批准 CL v0.98：CSHA 脱离作业启动' and S.APPROVAL_LINE == '批准 CL v0.98：CSHA 状态读取', 'differs')
    check('new directory, nothing of T7 reused on the server', R.PATHS['deploy_dir'].endswith('/code/task_CL98_csha_v1'), R.PATHS)


GROUPS = {'audit': g_audit, 'runner': g_runner, 'scan': g_scan}


def main():
    out = Path(sys.argv[1])
    for name, fn in GROUPS.items():
        try:
            fn()
        except Exception:
            import traceback
            check('group %s raised' % name, False, traceback.format_exc()[-1400:])
    failed = [c for c in CHECKS if not c['ok']]
    out.write_text(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': [c['name'] for c in CHECKS]}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'total': len(CHECKS), 'failed': len(failed)}))
    for f in failed:
        print('FAIL', f['name'].encode('ascii', 'replace').decode(), f['detail'].encode('ascii', 'replace').decode() if f['detail'] else '')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
