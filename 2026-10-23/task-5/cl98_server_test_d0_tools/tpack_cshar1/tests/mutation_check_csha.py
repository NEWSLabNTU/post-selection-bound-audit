"""CL v0.98 CSHA mutation check: each mutation is one defect put into a private copy of the tool; the tests must catch it.  The control copy, unchanged, must pass.  Inside the private tmpfs: ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_csha.py <out-json>
A test run's output goes to a file: a run that stops early can leave a job holding a pipe open, and nothing here waits on a pipe."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('job_csha.py', 'remote_csha_start.py', 'run_csha.py', 'run_csha_status.py')
ANOMALY = ['anomaly']
J, S, R, T = 'job_csha.py', 'remote_csha_start.py', 'run_csha.py', 'run_csha_status.py'
MUTATIONS = [
    # the job: the stop rule the ruling changed
    ('anomaly goes on to the next target', J, "                finish(ctx, 'stopped_anomaly', 'target %d %s: %s' % (index, row['conclusion'], row['why']), statuses)\n                return\n", "                continue\n", ['anomaly']),
    ('a change during the read goes on', J, "ANOMALIES = ('path_missing', 'not_regular', 'size_mismatch', 'read_error', 'changed_during_read')", "ANOMALIES = ('path_missing', 'not_regular', 'size_mismatch', 'read_error')", ['change']),
    ('a missing path goes on', J, "ANOMALIES = ('path_missing', 'not_regular',", "ANOMALIES = ('not_regular',", ['anomaly']),
    ('a size that differs goes on', J, "'size_mismatch', 'read_error', 'changed_during_read')", "'read_error', 'changed_during_read')", ['anomaly']),
    ('a read error goes on', J, "'size_mismatch', 'read_error', 'changed_during_read')", "'size_mismatch', 'changed_during_read')", ['anomaly']),
    ('a stopped group is written as passed', J, "'group_passed': state == 'completed'", "'group_passed': True", ['anomaly']),
    ('size not compared', J, "if before.st_size != size:", "if False:", ['anomaly']),
    ('a symlink component is followed', J, "if stat.S_ISLNK(s.st_mode):", "if False:", ['anomaly']),
    ('a non-file is read', J, "if not stat.S_ISREG(before.st_mode):", "if False:", ['anomaly']),
    ('reads past the limit', J, "fh.read(min(CHUNK, size - done))", "fh.read(CHUNK)", ['change']),
    ('no look after the read', J, "if row['stat_after'] != row['stat_before'] or row['stat_after_path'] != row['stat_before']:", "if False:", ['change']),
    ('a void digest stays a digest', J, "voided_sha256=digest.hexdigest(), why='the file differs after the read'", "sha256=digest.hexdigest(), why='the file differs after the read'", ['change']),
    ('a void digest is lost', J, "voided_sha256=digest.hexdigest(), why='the file differs after the read'", "why='the file differs after the read'", ['change']),
    ('job limit ignored', J, "return time.monotonic() - START >= PAYLOAD['limit_s']", "return False", ['limit']),
    ('job limit not checked in a read', J, "                if over_limit():\n                    return dict(row, conclusion='incomplete'", "                if False:\n                    return dict(row, conclusion='incomplete'", ['limit']),
    ('group read limit not checked', J, "if ctx['read_bytes'] + target['size'] > PAYLOAD['total_read_limit_bytes']:", "if False:", ['limit']),
    ('short total taken as whole', J, "if ctx['read_bytes'] != PAYLOAD['total_read_limit_bytes'] or any(s['status'] != 'read' for s in statuses):", "if False:", ['limit']),
    ('no kernel write limit', J, "resource.setrlimit(resource.RLIMIT_FSIZE, (PAYLOAD['file_write_limit_bytes'], PAYLOAD['file_write_limit_bytes']))", "pass", ['limit']),
    ('no result rows', J, "            append_result(results, row)\n", "", ['full']),
    ('another label', J, "'label': PAYLOAD['label'], 'time_start_ns'", "'label': 'old receipt value', 'time_start_ns'", ['full']),
    ('out of table order', J, "for index, target in enumerate(TARGETS):", "for index, target in reversed(list(enumerate(TARGETS))):", ['full']),
    ('a digest of something else', J, "digest.update(data)", "digest.update(data[:-1])", ['full']),
    ('job asks nothing of its payload binding', J, "    if hashlib.sha256(data).hexdigest() != want:\n", "    if False:\n", ['refuse']),
    # the start
    ('start: ACTIVE ignored', S, "    if active:\n", "    if False:\n", ['refuse']),
    ('start: floor ignored', S, "if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - LEDGER['write_ceiling_bytes'] < LEDGER['floor_bytes']:", "if False:", ['refuse']),
    ('start: in flight left out', S, "free - status.get('inflight_unwritten_bytes', 0) - LEDGER['write_ceiling_bytes']", "free - LEDGER['write_ceiling_bytes']", ['refuse']),
    ('start: token count ignored', S, "        if len(found) != 1:\n", "        if False:\n", ['refuse']),
    ('start: ledger row not compared', S, "elif found[0].get('state') != root['ledger_state'] or found[0].get('output_root') != root['root']:", "elif False:", ['refuse']),
    ('start: receipts not read', S, "problems = check_ledger() + check_logind() + check_receipts() + check_targets()", "problems = check_ledger() + check_logind() + check_targets()", ['refuse']),
    ('start: receipt SHA not compared', S, "        if not row['equal']:\n", "        if False:\n", ['refuse']),
    ('start: targets not looked at', S, "problems = check_ledger() + check_logind() + check_receipts() + check_targets()", "problems = check_ledger() + check_logind() + check_receipts()", ['refuse']),
    ('start: target size not compared', S, "if not stat.S_ISREG(s.st_mode) or s.st_size != target['size']:", "if not stat.S_ISREG(s.st_mode):", ['refuse']),
    ('start: logind not read', S, "problems = check_ledger() + check_logind() + check_receipts() + check_targets()", "problems = check_ledger() + check_receipts() + check_targets()", ['refuse']),
    ('start: account not compared', S, "if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):", "if False:", ['refuse']),
    ('start: payload bytes not compared', S, "            if sha(data) != spec['sha256']:\n", "            if False:\n", ['refuse']),
    ('start: not its own session', S, "start_new_session=True", "start_new_session=False", ['status']),
    ('start: stdin inherited', S, "proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd", "proc = subprocess.Popen(argv, stdout=out_fd", ['status']),
    ('start: start identity not recorded', S, "write_read_back(JOB_DIR + '/job_started.json', (json.dumps(facts, sort_keys=True, indent=1) + '\\n').encode('utf-8'))", "pass", ['full', 'status']),
    ('start: second request to the ledger', S, "problems = check_ledger() + check_logind()", "read_status(); problems = check_ledger() + check_logind()", ['full']),
    # revision r1: the file lists
    ('file lists: left out', R, "    return targets + lists, identity, sources\n", "    return targets, identity, sources\n", ['local']),
    ('file lists: first instead of last', R, "    return targets + lists, identity, sources\n", "    return lists + targets, identity, sources\n", ['local']),
    ('file lists: total not compared', R, "    if sum(t['size'] for t in lists) != FILE_LIST_TOTAL:\n", "    if False:\n", ['local']),
    ('file lists: r2 not compared', R, "    if not any(t['path'].endswith('-0003-autobot-full-r2/file_list.pkl') for t in lists) or not any(t['path'].endswith('-0006-autobot-full-r2/file_list.pkl') for t in lists):\n", "    if False:\n", ['local']),
    ('file lists: record SHA not compared', R, "    data = (root / rel).read_bytes()\n    if C.sha(data) != want:\n        raise AuditProblem('%s differs from its registered SHA' % rel)\n    return json.loads(data.decode('utf-8'))\n", "    data = (root / rel).read_bytes()\n    return json.loads(data.decode('utf-8'))\n", ['local']),
    ('file lists: 0008 record SHA not compared', R, "        data = (root / rel).read_bytes()\n        if C.sha(data) != want:\n            raise AuditProblem('%s differs from its registered SHA' % rel)\n        rows =", "        data = (root / rel).read_bytes()\n        rows =", ['local']),
    ('file lists: a poll snapshot not the final', R, "    if h5_bytes is not None and listing.get('0.h5') != h5_bytes:\n", "    if False:\n", ['local']),
    ('file lists: two sizes taken', R, "    if len(found) != 1:\n        raise AuditProblem('%s: %d sizes of file_list.pkl' % (where, len(found)))\n", "", ['local']),
    ('file lists: another name taken', R, "        if type(node.get('file_list.pkl')) is int:\n            found.add(node['file_list.pkl'])\n", "        for k, v in node.items():\n            if str(k).endswith('file_list.pkl') and type(v) is int:\n                found.add(v)\n", ['local']),
    ('file lists: pairs not read', R, "        if len(node) == 2 and node[0] == 'file_list.pkl' and type(node[1]) is int:\n            found.add(node[1])\n", "", ['local']),
    ('file lists: the 0001 poll not compared', R, "        if polled != size:\n", "        if False:\n", ['local']),
    ('file lists: into the start list', R, "    receipts = receipt_list(identity, root)\n", "    receipts = receipt_list(identity, root) + [{'batch': '0001', 'path': targets[32]['path'], 'sha256': '0' * 64}]\n", ['local']),
    # the runners and their judgement
    ('table: total not compared', R, "if sum(t['size'] for t in targets) != REGISTERED_TOTAL:", "if False:", ['local']),
    ('table: tables not compared', R, "    if wanted != targets:\n", "    if False:\n", ['local']),
    ('table: r2 lock removed', R, "if not r2.endswith('-0003-autobot-full-r2') or any('-0003-autobot-full/' in t['path'] for t in targets):", "if False:", ['local']),
    ('table: repeats accepted', R, "if len({t['path'] for t in targets}) != EXPECTED_TARGETS:", "if False:", ['local']),
    ('table: numbering not read', R, "if [r[0] for r in table_rows(text, '## 现算目标')] != [str(i) for i in range(1, EXPECTED_TARGETS + 1)]:", "if False:", ['local']),
    ('limit: the old one per cent back', R, "'total_read_limit_bytes': sum(t['size'] for t in targets), 'limit_s'", "'total_read_limit_bytes': sum(t['size'] for t in targets) * 101 // 100, 'limit_s'", ['local']),
    ('limit: job limit changed', R, "JOB_LIMIT_S = 86400", "JOB_LIMIT_S = 864000", ['local']),
    ('limit: write limit changed', R, "FILE_WRITE_LIMIT = 4 * MIB", "FILE_WRITE_LIMIT = 8 * MIB", ['local']),
    ('receipts: copy not compared', R, "            if C.sha(data) != want:\n", "            if False:\n", ['local']),
    ('receipts: poll not compared', R, "            if C.sha(data) != poll_sha:\n", "            if False:\n", ['local']),
    ('receipts: two SHAs accepted', R, "    if len(found) != 1:\n        raise AuditProblem('batch %s: %d receipt SHAs in the table' % (row['batch'], len(found)))\n", "", ['local']),
    ('judge: unknown read as started', R, "if result['exit_code'] != 0 or result['remote_completion_unknown']:", "if False:", ['local']),
    ('judge: a refused start read as started', R, "    elif done.get('started') is True:\n", "    elif True:\n", ['local']),
    ('status: a passed group without completed', T, "whole = state == 'TERMINAL' and (terminal or {}).get('state') == 'completed' and ", "whole = ", ['status']),
    ('status: a short file passes', T, "and len(results) == (terminal or {}).get('targets_total') ", "", ['status']),
    ('status: anomaly rows pass', T, " and all(r.get('conclusion') == 'read' and r.get('sha256') for r in results)", "", ['status']),
    ('status: a cut line stops the judgement', T, "            except ValueError:\n                out.append({'conclusion': 'unparsable_line', 'why': line[:200]})\n", "            except KeyError:\n                pass\n", ['limit']),
    ('status: gone read as running', T, "    if ps_job and ps_job.get('running'):\n", "    if ps_job:\n", ['status']),
]


def run_tests(under, groups):
    """Exit 0 means every check passed, which for a mutation means it was not caught.  All groups asked for run even if one fails."""
    env = dict(os.environ)
    env['CL98_CSHA_UNDER_TEST'] = str(under)
    rc = 0
    for group in groups:
        with tempfile.TemporaryDirectory() as tmp:
            if group == 'local':
                argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_run_csha.py'), tmp + '/o.json']
            else:
                argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_remote_csha.py'), tmp + '/o.json', group]
            with open(tmp + '/out.txt', 'wb') as out:
                proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env, cwd=str(under), start_new_session=True)
                try:
                    code = proc.wait(timeout=240)
                except subprocess.TimeoutExpired:
                    code = 'timeout'
                    os.killpg(proc.pid, 9)  # this run's own fixture, inside this private namespace
                    proc.wait()
            if code != 0:
                rc = code
    return rc


def main():
    out = Path(sys.argv[1])
    wanted = sys.argv[2:]
    results = []
    base = Path(tempfile.mkdtemp(dir='/tmp'))
    control = base / 'control'
    control.mkdir()
    for name in FILES:
        shutil.copy(REAL / name, control / name)
    t0 = time.time()
    control_rc = run_tests(control, ['full', 'file_list', 'anomaly', 'change', 'limit', 'refuse', 'status', 'local'])
    print('control', control_rc, round(time.time() - t0, 1), flush=True)
    for i, (name, fname, old, new, groups) in enumerate(MUTATIONS):
        if wanted and not any(w in name for w in wanted):
            continue
        under = base / ('m%03d' % i)
        under.mkdir()
        for f in FILES:
            shutil.copy(REAL / f, under / f)
        src = (under / fname).read_text(encoding='utf-8')
        if src.count(old) < 1:
            results.append({'name': name, 'file': fname, 'caught': False, 'state': 'did not apply'})
            print('NOT APPLIED', name, flush=True)
            continue
        (under / fname).write_text(src.replace(old, new), encoding='utf-8')
        t1 = time.time()
        rc = run_tests(under, groups)
        results.append({'name': name, 'file': fname, 'groups': groups, 'caught': rc != 0, 'exit': rc, 'seconds': round(time.time() - t1, 1)})
        print('caught' if rc != 0 else 'SURVIVED', name, rc, round(time.time() - t1, 1), flush=True)
        out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
        shutil.rmtree(under, ignore_errors=True)
    out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'seconds': round(time.time() - t0, 1), 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']]}, ensure_ascii=False))
    return 0 if control_rc == 0 and all(r['caught'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
