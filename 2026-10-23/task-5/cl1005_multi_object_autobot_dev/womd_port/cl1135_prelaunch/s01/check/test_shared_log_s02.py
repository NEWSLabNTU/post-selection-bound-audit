"""P-9 on made-up logs (the real shared log is not opened).  usage: test_shared_log_s01.py cases | rehearse | close POST_EXIT.json
rehearse: the start line of the 241 rehearsal, read back; its digest goes to stage/REH_LINE_SHA.txt.  close: its end line."""
import hashlib
import json
import os
import re
import subprocess
import sys

D = 'records/log_s02'
os.makedirs(D, exist_ok=True)
P = lambda n: os.path.join(D, n)  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
rd = lambda n: open(P(n), 'rb').read()  # noqa: E731
OLD = '# made-up access log\n\n## 第 1 条\n\n{"kind": "start", "purpose": "something else"}\n{"kind": "broken, of another purpose"\n文字\n'.encode('utf-8')
R = sha(open('stage_r2/NOT_A_RULING.txt', 'rb').read())
bad = n = 0


def w(name, b):
    with open(P(name), 'xb') as f:
        f.write(b)
    return P(name)


def run(name, *a, rc=0, want=''):
    global bad, n
    r = subprocess.run([sys.executable, '-B', 'stage_r2/shared_log.py', *a], capture_output=True, encoding='utf-8')
    ok = r.returncode == rc and want in r.stdout
    bad += not ok
    n += 1
    print('%s | expected rc %d, text %r | observed rc %d | %s\n   %s%s' % (name, rc, want, r.returncode, 'OK' if ok else 'DIFFERENT', r.stdout.replace('\n', '\n   '), r.stderr))
    return r.stdout


def draft(o, which, log, extra=()):
    global bad, n
    d = open('../../DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md', encoding='utf-8').read()
    dr = re.findall(r'```text\n(\{"kind": .*?\})\n```', d, re.S)[which]
    line = re.search(r'^LINE (.*)$', o, re.M).group(1)
    j = json.loads(line)
    keys = set(re.findall(r'"([a-z0-9_]+)": ', dr)) | set(extra)
    fixed = {k: v for k, v in re.findall(r'"([a-z0-9_]+)": "([^"<]+)"', dr)}
    ok = set(j) == keys and all(str(j[k]) == v for k, v in fixed.items()) and sha(line.encode()) in o and line.encode() + b'\n' in rd(log) and rd(log).startswith(OLD)
    bad += not ok
    n += 1
    print('fields against the draft of delivery section 7 | expected %s | observed %s | %s' % (sorted(keys), sorted(j), 'OK' if ok else 'DIFFERENT'))
    return j


if sys.argv[1] == 'rehearse':
    w('REH_LOG.md', OLD)
    run('start', 'start', P('REH_LOG.md'), R, P('REH_RECORD.txt'), '## 第 2 条（演练）', want='only this was added: True')
    run('read back', 'readback', P('REH_LOG.md'), P('REH_RECORD.txt'), want='READBACK OK')
    with open('stage_r2/REH_LINE_SHA.txt', 'x', newline='\n') as f:
        f.write(rd('REH_RECORD.txt').decode())
elif sys.argv[1] == 'close':
    o = run('end from the evidence of the rehearsal', 'end', P('REH_LOG.md'), rd('REH_RECORD.txt').decode().strip(), sys.argv[2], want='only this was added: True')
    j = draft(o, 1, 'REH_LOG.md', ['start_line_sha256'])
    ok = (j['exit_code'], j['outcome'], j['stage'], j['label_openings']) == (0, 'complete', 'finish', 1) and all(re.fullmatch('[0-9a-f]{64}', j[k]) for k in ('results_main_sha256', 'results_descriptive_sha256', 'server_log_sha256', 'access_record_sha256'))
    bad += not ok
    n += 1
    print('values of the end line | expected 0 complete finish 1 and four digests | %s' % ('OK' if ok else 'DIFFERENT'))
    run('second end', 'end', P('REH_LOG.md'), rd('REH_RECORD.txt').decode().strip(), sys.argv[2], rc=3, want='no open start line')
    run('start after the opening is used', 'start', P('REH_LOG.md'), R, P('REH_RECORD_2.txt'), rc=3, want='the one opening of this purpose is used')
else:
    full = {'1_access_record': {'sha256': 'd' * 64}, '2_event_log': {'last_stage': 'main'}, '3_server_log': {'sha256': 'c' * 64}, '4_exit': {'returncode': None, 'signal': 9, 'raw': 137},
            'final_record': {'name': None, 'sha256': None, 'outcome': None, 'stage': None}, 'results_main_sha256': None, 'results_descriptive_sha256': None, 'label_openings': 1, 'disagreements': []}
    w('KILLED.json', json.dumps(full).encode())
    w('A.md', OLD)
    o = run('start', 'start', P('A.md'), R, P('A.rec'), want='only this was added: True')
    draft(o, 0, 'A.md')
    run('read back', 'readback', P('A.md'), P('A.rec'), want='READBACK OK')
    k = rd('A.rec').decode().strip()
    b = rd('A.md')
    i = b.index(b'"scenarios": 5867') + 16
    w('A_one_byte.md', b[:i] + b'8' + b[i + 1:])
    run('one byte of the start line changed in a copy', 'readback', P('A_one_byte.md'), P('A.rec'), rc=5, want='READBACK FAILED')
    before = b
    run('second start while the first is open', 'start', P('A.md'), R, P('A2.rec'), rc=3, want='has no end line')
    line = [x for x in b.split(b'\n') if sha(x) == k][0]
    for nm, add, text in (('repeated start line', line + b'\n', 'is there twice'), ('broken line of this purpose', line[:-9] + b'\n', 'broken'), ('log ends without a line end', b'text', 'has no line end'), ('end line without a start line', b'{"kind": "end", "purpose": "CL1005-WOMD-multi-object-single-read", "start_line_sha256": "x"}\n', 'has no start line')):
        f = w(nm.replace(' ', '_') + '.md', b + add)
        run(nm, 'start', f, R, P('none.rec'), rc=3, want=text)
        if rd(nm.replace(' ', '_') + '.md') != b + add:
            bad += 1
            print('   the refused log was changed DIFFERENT')
    run('gate refused: end line, openings 0', 'end', P('A.md'), k, '--not-started', '门拒绝：GPU0 空闲显存不足', want='"label_openings": 0')
    o = run('a new start after an unused one', 'start', P('A.md'), R, P('A3.rec'), want='only this was added: True')
    k3 = rd('A3.rec').decode().strip()
    o = run('end after the process was ended by a signal', 'end', P('A.md'), k3, P('KILLED.json'), want='"exit_code": "signal 9"')
    draft(o, 1, 'A.md', ['start_line_sha256'])
    run('start after that', 'start', P('A.md'), R, P('A4.rec'), rc=3, want='is used or not known to be unused')
    w('B.md', OLD)
    run('start, other log', 'start', P('B.md'), R, P('B.rec'), want='only this was added: True')
    run('evidence lost: unknown stays unknown', 'end', P('B.md'), rd('B.rec').decode().strip(), '--unclear', '采证目录缺失', want='"label_openings": "未知"')
    run('start after an unknown one', 'start', P('B.md'), R, P('B2.rec'), rc=3, want='is used or not known to be unused')
    run('ruling digest malformed', 'start', P('B.md'), 'abc', P('B3.rec'), rc=3, want='digest of the owner ruling')
print('TEST_SHARED_LOG', sys.argv[1], n, 'checks', 'FAIL' if bad else 'PASS')
sys.exit(1 if bad else 0)
