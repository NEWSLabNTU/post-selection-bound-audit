#!/usr/bin/env python3
"""CL447 watch v8: the package after the second review (wf_0cad52b5-868), generated from files that are all kept.

Use: no PASS is recorded as checked without its receipt, and no correct start is stopped by its own check.
check_receipts_v2.py   the new rows always come from the poll's own payload; with a fetch, 0020's receipt is always
                       verified from the fetch (life-01, life-02, exec-03)
check_start_v5.py      a watch that ended after a judged first poll, by reporting a later poll, is not a failed start
                       (exec-05, life-07); the process listing is never terminated (exec-06)
RUNBOOK_v3.md          receipts are taken from the last round whose receipts were checked (exec-04), also after a
                       RELEASE STOP (life-06); which fetch round is meant
steps_v8_v2.sh         the names above, and pins_v2.sha256
release_v8_v3.py       the names above; no other change
test_release_v4.py     the same 58 cases and expectations on those files, plus the cases for these findings
argv: <code/watch_v8 dir>
"""
import os
import sys

sys.dont_write_bytecode = True
D = sys.argv[1]
made = {}


def derive(src, dst, changes):
    s = open(os.path.join(D, src), encoding='utf-8', newline='').read()
    for old, new, times in changes:
        if s.count(old) != times:
            sys.exit('%d, expected %d, in %s: %s' % (s.count(old), times, src, old[:70]))
        s = s.replace(old, new)
    made[dst] = s


derive('check_receipts_v1.py', 'check_receipts_v2.py', [
    ("Use: no PASS is missed",
     "v2, from v1 by make_package_v3.py: new rows always come from the poll itself; a fetch serves only 0020, always verified.\n\n"
     "Use: no PASS is missed", 1),
    ("    cur, old = progress(extra or poll + '.b64'), progress(prev + '.b64')\n",
     "    cur, old = progress(poll + '.b64'), progress(prev + '.b64')\n"
     "    fetched = progress(extra) if extra else None\n"
     "    if extra and fetched[:len(cur)] != cur:\n"
     "        bad.append('the fetch is not the poll plus new lines')\n", 1),
    ("    done = {}\n    for x in cur:\n",
     "    if extra:\n"
     "        last = [r for r in map(json.loads, fetched) if r.get('batch') == 'train-s02-batch-0020' and r.get('status') == 'PASS']\n"
     "        if len(last) != 1:\n"
     "            bad.append('the fetch has not exactly one PASS row of 0020')\n"
     "        new += [r for r in last if r not in new]\n"
     "    done = {}\n    for x in (fetched if extra else cur):\n", 1),
])

derive('check_start_v4.py', 'check_start_v5.py', [
    ("v4, from v3 by",
     "v5, from v4 by make_package_v3.py: ended after a judged first poll by reporting a later one is accepted (exit 0, 1, 2,\n"
     "    3, 5; still never 4, 6, 7); the process listing is waited for, never terminated.\n"
     "v4, from v3 by", 1),
    ("proc = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', ps], stdin=subprocess.DEVNULL,\n"
     "                      capture_output=True, timeout=60)\n"
     "out = proc.stdout.decode('utf-8', 'replace')\n",
     "proc = subprocess.Popen(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', ps], stdin=subprocess.DEVNULL,\n"
     "                        stdout=subprocess.PIPE, stderr=subprocess.PIPE)\n"
     "try:\n"
     "    out = proc.communicate(timeout=60)[0].decode('utf-8', 'replace')\n"
     "except subprocess.TimeoutExpired:\n"
     "    check('C4 process list readable', False, 'pid %d still runs; left running' % proc.pid)\n"
     "    print('START_CHECK STOP')\n"
     "    sys.stdout.flush()\n"
     "    os._exit(1)\n", 1),
    ("    line = {'2': 'DRIVER_GONE', '3': 'EVENT', '5': 'RELAY_CASE'}.get(m.group(1))\n"
     "    ok = bool(line) and any(x.startswith(line + ' ') and x.endswith(os.path.basename(POLL)) for x in said.split('\\n'))\n",
     "    code = m.group(1)\n"
     "    line = {'0': 'PROGRESS', '2': 'DRIVER_GONE', '3': 'EVENT', '5': 'RELAY_CASE'}.get(code)\n"
     "    first, judged = os.path.basename(POLL), os.path.isfile(POLL + '.cases_new')\n"
     "    named = [x.split('/')[-1] for x in said.split('\\n') if line and x.startswith(line + ' ')]\n"
     "    ok = any((n == first and code != '0') or (n > first and judged) for n in named)\n"
     "    ok = ok or (code == '1' and judged and 'WATCH_24H' in said.split('\\n'))\n", 1),
])

NAMES = [('check_receipts_v1.py', 'check_receipts_v2.py'), ('check_start_v4.py', 'check_start_v5.py')]
derive('steps_v8_v1.sh', 'steps_v8_v2.sh', [
    ('RUNBOOK_v2', 'RUNBOOK_v3', 1),
    ('PINS=$R/pins.sha256', 'PINS=$R/pins_v2.sha256', 1),
    ('$C/release_v8_v2.py', '$C/release_v8_v3.py', 1),
    ('$C/check_start_v4.py', '$C/check_start_v5.py', 1),
    ('$C/check_receipts_v1.py', '$C/check_receipts_v2.py', 2),
    ('<previous clean S> [<saved fetch of 0020>]', '<S of the last round checked> [<saved fetch of 0020>]', 1),
])

derive('release_v8_v2.py', 'release_v8_v3.py', [
    ('v2, supersedes release_v8_v1.py',
     'v3, from v2 by make_package_v3.py: only the names of the bound files changed.\n\nv2, supersedes release_v8_v1.py', 1),
    ("SELF = 'code/watch_v8/release_v8_v2.py'", "SELF = 'code/watch_v8/release_v8_v3.py'", 1),
    ('code/watch_v8/steps_v8_v1.sh', 'code/watch_v8/steps_v8_v2.sh', 1),
    ('code/watch_v8/RUNBOOK_v2.md', 'code/watch_v8/RUNBOOK_v3.md', 1),
] + [('code/watch_v8/' + a, 'code/watch_v8/' + b, 1) for a, b in NAMES])

derive('RUNBOOK_v2.md', 'RUNBOOK_v3.md', [
    ('步骤 v2（取代 RUNBOOK_v1.md；v1 从未执行）', '步骤 v3（取代 v2；v1、v2 都没有在事件上执行过）', 1),
    ('steps_v8_v1.sh', 'steps_v8_v2.sh', 1),
    ('`WOUT` 是那次后台任务的输出文件。',
     '`WOUT` 是那次后台任务的输出文件。`P0` 是**上一次做过 `receipts` 且没有 STOP 的那一轮**（起点 `20261123T005118`），不是“前一轮干净轮”：进度行恰在一轮的 tail 与 tar 之间写入时，只有这样比才不会漏。', 1),
    ('不补建、不修脚本，保存输出，立即报告。',
     '不补建、不修脚本，保存输出；仍做一次 `receipts <EVENT 的 S> <P0>`（只读本地），然后立即报告。', 1),
    ('先 `receipts <EVENT 的 S> <前一轮干净轮的 S>`', '先 `receipts <EVENT 的 S> <P0>`', 1),
    ('先 `receipts <退出轮的 S> <前一轮干净轮的 S>`', '先 `receipts <退出轮的 S> <P0>`', 1),
    ('再 `receipts <S> <前一轮的 S> <该输出>`。',
     '再对同一轮做 `receipts <S> <同一个 P0> <该输出>`：新行只取那一轮自己的，取回的文件只用于 0020，而且一定核它。', 1),
])

derive('test_release_v3.py', 'test_release_v4.py', [
    ('v3, from v2 by code/watch_v8/make_test_v3.py',
     'v4, from v3 by make_package_v3.py: the v3 package; the same 58 cases, plus Q (receipts with a fetch) and E (a watch\n'
     'that ended after its first poll; the process list is substituted, as v7 is running).\n\n'
     'v3, from v2 by code/watch_v8/make_test_v3.py', 1),
    ('import hashlib\n', 'import base64\nimport hashlib\nimport io\n', 1),
    ('import sys\nimport time\n', 'import sys\nimport tarfile\nimport time\n', 1),
    ('code/watch_v8/steps_v8_v1.sh', 'code/watch_v8/steps_v8_v2.sh', 5),
    ('code/watch_v8/release_v8_v2.py', 'code/watch_v8/release_v8_v3.py', 1),
    ('records/watch_v8/pins.sha256', 'records/watch_v8/pins_v2.sha256', 6),
    ("print('PREP_TEST %s cases", '''
def payload(files):
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode='w:gz') as t:
        for name, data in sorted(files.items()):
            info = tarfile.TarInfo(name)
            info.size = len(data)
            t.addfile(info, io.BytesIO(data))
    return base64.b64encode(raw.getvalue()) + b'\\r\\n'


blob = base64.b64decode(max(read(POLL + '.b64').splitlines(), key=len))
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    base = {x.name: t.extractfile(x).read() for x in t if x.isfile()}
PR, LE = 'runtime/progress.jsonl', 'runtime/space_ledger.jsonl'
R20 = 'runtime/train-s02-batch-0020/attempt-1/BATCH_RECEIPT.json'
made20 = json.loads(base['runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json'])
made20['batch_id'] = 'train-s02-batch-0020'
made20 = json.dumps(made20, sort_keys=True).encode()
row = lambda batch, digest: (json.dumps({'attempt': 1, 'batch': 'train-s02-batch-' + batch, 'status': 'PASS',
                                         't': '2026-11-23T08:00:00+0800', 'receipt_sha256': digest}) + '\\n').encode()
gate = [json.loads(x) for x in text(base[LE]).split('\\n') if 'batch-0016' in x][-1]
gate['batch_id'] = 'train-s02-batch-0020'
ledger = base[LE] + (json.dumps(gate) + '\\n').encode()
with20 = base[PR] + row('0020', sha(made20))
later = with20 + row('0019', '9' * 64)
fetch = lambda prog, receipt=True: payload(dict({PR: prog, LE: ledger}, **({R20: made20} if receipt else {})))
QUERY = {  # previous progress, poll progress, fetch, exit, is 0020's receipt verified
    'Q01_no_fetch':          (base[PR], with20, None, 3, False),
    'Q02_fetch':             (base[PR], with20, fetch(with20), 0, True),
    'Q03_fetch_newer_row':   (base[PR], with20, fetch(later), 0, True),
    'Q04_0020_not_new':      (with20, with20, fetch(with20), 0, True),
    'Q05_fetch_no_receipt':  (with20, with20, fetch(with20, False), 1, False),
    'Q06_fetch_wrong_sha':   (base[PR], base[PR] + row('0020', '2' * 64), fetch(base[PR] + row('0020', '2' * 64)), 1, True),
    'Q07_fetch_other_lines': (base[PR], with20, fetch(base[PR] + row('0020', '3' * 64)), 1, True),
}
b = roots['T01'][1]
for name, (was, cur, extra, want, verified) in QUERY.items():
    d = '%s/%s' % (OUT, name.split('_')[0])
    new(d + '/prev.b64', payload(dict(base, **{PR: was})))
    new(d + '/poll.b64', payload(dict(base, **{PR: cur, LE: ledger})))
    args = [sys.executable, '-B', b + '/code/watch_v8/check_receipts_v2.py', b, d + '/poll', d + '/prev', d + '/out']
    if extra:
        args.append(new(d + '/fetch.txt', extra))
    r = go(args)
    new(d + '/receipts.txt', r.stdout + r.stderr)
    why = []
    if r.returncode != want:
        why.append('exit %s, expected %s' % (r.returncode, want))
    if os.path.exists(d + '/out/verify_0020.txt') != verified:
        why.append('0020 verified on the wrong side')
    record(name, why, 'exit=%s' % r.returncode)

NOBODY = """import runpy, subprocess, sys
class Listing:
    pid, returncode = 0, 0
    def __init__(self, *a, **k):
        pass
    def communicate(self, timeout=None):
        return b'1 bash.exe unrelated', b''
subprocess.Popen = Listing
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
"""
C01 = roots['T01'][0].replace('/T01/t', '/C01/t')
b, first = C01 + '/b', '%s/b/raw/watch_v3g_v7/state_%s' % (C01, AFTER)
next_poll = first.replace(AFTER, '20261123T070500')
ENDED = {  # the watch's output, C4 holds
    'E01_progress_later':   ('PROGRESS %s\\n{}\\nexit 0\\n' % next_poll, True),
    'E02_event_first_poll': ('EVENT %s\\nalert\\nexit 3\\n' % first, True),
    'E03_event_later':      ('EVENT %s\\nalert\\nexit 3\\n' % next_poll, True),
    'E04_driver_gone':      ('DRIVER_GONE %s\\nexit 2\\n' % next_poll, True),
    'E05_24h':              ('WATCH_24H\\nexit 1\\n', True),
    'E06_own_fault':        ('STATE_SOURCE_ERROR %s\\nexit 7\\n' % next_poll, False),
    'E07_progress_unnamed': ('exit 0\\n', False),
    'E08_event_older_poll': ('EVENT %s\\nalert\\nexit 3\\n' % first.replace(AFTER, BEFORE), False),
}
for name, (output, holds) in ENDED.items():
    d = '%s/%s' % (OUT, name.split('_')[0])
    live = new(d + '/v8.output', 'START_GATE OK\\n' + output + '\\n[exited with code 0]\\n')
    r = go([sys.executable, '-B', '-c', NOBODY, b + '/code/watch_v8/check_start_v5.py', b, C01,
            'records/watch_v8/pins_v2.sha256', 'records/watch_v8/event_%s/release.sha256' % S,
            '%s/records/watch_v8/event_%s.txt' % (b, S), first, live])
    said = text(r.stdout + r.stderr)
    new(d + '/check.txt', said)
    record(name, [] if (r.returncode == 0) == holds and ('START_CHECK CHECKS_PASS' in said) == holds
           and 'C4 v8 ended with a report' in said else ['C4 on the wrong side'], 'exit=%s' % r.returncode)

print('PREP_TEST %s cases''', 1),
])

for dst, s in made.items():
    if dst.endswith('.py'):
        compile(s, dst, 'exec')
for dst, s in made.items():
    if os.path.exists(os.path.join(D, dst)):
        sys.exit('exists: ' + dst)
for dst, s in made.items():
    with open(os.path.join(D, dst), 'x', encoding='utf-8', newline='') as f:
        f.write(s)
    print('WRITTEN', dst)
