"""P-9, local rehearsal of the two log scripts on a made-up log in records/log_test (the real shared log is not opened).
Cases: normal start and end; second start while open; end without start; wrong final record; run without final record."""
import hashlib
import json
import os
import re
import subprocess
import sys

D = 'records/log_test'
os.makedirs(D)
P = lambda n: os.path.join(D, n)  # noqa: E731
w = lambda n, b: open(P(n), 'xb').write(b)  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
OLD = '# made-up access log\n\n## 第 1 条\n\n{"kind": "start", "purpose": "something else"}\n文字，末行没有换行'.encode('utf-8')
w('LOG.md', OLD); w('LOG_B.md', OLD + b'\n')
done = {'outcome': 'complete', 'label_openings': 1, 'exit_code': 0, 'results': {'RESULTS_MAIN.json': 'a' * 64, 'RESULTS_DESCRIPTIVE.json': 'b' * 64}}
b = json.dumps(done).encode(); w('DONE.json', b)
facts = {'exit_code': 0, 'final_record': 'DONE.json', 'final_record_sha256': sha(b), 'results_main_sha256': 'a' * 64, 'results_descriptive_sha256': 'b' * 64, 'server_log_sha256': 'c' * 64, 'access_record_sha256': 'd' * 64}
w('FACTS.json', json.dumps(facts).encode())
w('FACTS_BAD.json', json.dumps(dict(facts, results_main_sha256='e' * 64)).encode())
w('FACTS_KILLED.json', json.dumps(dict(facts, exit_code=137, final_record=None, final_record_sha256=None, results_main_sha256=None, results_descriptive_sha256=None)).encode())
bad = 0


def run(name, script, *a, rc=0, want=''):
    global bad
    r = subprocess.run([sys.executable, '-B', 'code/' + script, *a], capture_output=True, encoding='utf-8', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    ok = r.returncode == rc and want in r.stdout
    bad += not ok
    print('%s | expected rc %d, text %r | observed rc %d | %s\n%s%s' % (name, rc, want, r.returncode, 'OK' if ok else 'DIFFERENT', r.stdout, r.stderr))
    return r.stdout


R = 'f' * 64
run('end without start', 'shared_log_end.py', P('LOG.md'), P('FACTS.json'), P('DONE.json'), rc=3, want='no open start line')
o1 = run('start', 'shared_log_start.py', P('LOG.md'), R, '## 第 2 条', want='only this was added: True')
run('second start while open', 'shared_log_start.py', P('LOG.md'), R, rc=3, want='has no end line')
run('result digests differ', 'shared_log_end.py', P('LOG.md'), P('FACTS_BAD.json'), P('DONE.json'), rc=3, want='result digests differ')
run('final record missing', 'shared_log_end.py', P('LOG.md'), P('FACTS.json'), '-', rc=3, want='does not match')
o2 = run('end', 'shared_log_end.py', P('LOG.md'), P('FACTS.json'), P('DONE.json'), want='only this was added: True')
run('second end', 'shared_log_end.py', P('LOG.md'), P('FACTS.json'), P('DONE.json'), rc=3, want='no open start line')
run('start, other log', 'shared_log_start.py', P('LOG_B.md'), R, want='only this was added: True')
o3 = run('end after a killed run', 'shared_log_end.py', P('LOG_B.md'), P('FACTS_KILLED.json'), '-', want='only this was added: True')
run('ruling digest malformed', 'shared_log_start.py', P('LOG_B.md'), 'abc', rc=3, want='arguments')
# the fields and their order against the two drafts of delivery section 7, and the printed digests against the file
d = open('../DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md', encoding='utf-8').read()
drafts = re.findall(r'```text\n(\{"kind": .*?\})\n```', d, re.S)
for o, dr, nm in ((o1, drafts[0], 'start'), (o2, drafts[1], 'end'), (o3, drafts[1], 'end')):
    line = re.search(r'^LINE (.*)$', o, re.M).group(1)
    j = json.loads(line)
    keys = re.findall(r'"([a-z0-9_]+)": ', dr)
    fixed = {k: v for k, v in re.findall(r'"([a-z0-9_]+)": "([^"<]+)"', dr)}
    log = open(P('LOG_B.md' if o is o3 else 'LOG.md'), 'rb').read()
    ok = list(j) == keys and all(str(j[k]) == v for k, v in fixed.items()) and sha(line.encode()) in o and line.encode() + b'\n' in log and log.startswith(OLD)
    bad += not ok
    print('%s line | expected fields %s and %d fixed texts of the draft | observed fields %s | %s' % (nm, keys, len(fixed), list(j), 'OK' if ok else 'DIFFERENT'))
print('TEST_SHARED_LOG', 'FAIL' if bad else 'PASS')
