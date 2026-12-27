"""Tests of place_release.py on the PC with stand-in documents.  usage: python -B test_place_release.py WORK_DIR(new) BASH_EXE      (Git Bash by full path)"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import place_release as R

W, BASH = Path(sys.argv[1]), sys.argv[2]
W.mkdir(parents=True)
q = json.loads((R.H / 'QUEUE_S06.json').read_bytes())
jobs = {(t['name'], lane): v for t in q['tasks'] for lane, v in t['on'].items() if 'job_sha256' in v}
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('PASS' if good else 'FAIL', name, note)


def doc(name, text, receipt='RESULT: PASS\n', digest=None):
    p = W / name
    p.write_bytes(text.encode('utf-8'))
    s = hashlib.sha256(p.read_bytes()).hexdigest()
    (W / (name + '.receipt')).write_bytes(('digest %s\n%s' % (digest or s, receipt)).encode())
    return str(p), s, str(W / (name + '.receipt'))


def refused(a):
    try:
        R.build(*a)
        return ''
    except SystemExit as e:
        return str(e)


two = [jobs[k]['job_sha256'] for k in (('formal_s06', 'gpu1'), ('certificate_s06', 'gpu1'), ('certificate_s06', 'gpu0'))]
good = doc('RELEASE_测试.md', '放行\n' + '\n'.join(two))
check('a wrong digest is refused', refused((good[0], '0' * 64, good[2])) == 'REFUSED: release digest')
check('a receipt that refuses is refused', refused(doc('b.md', '\n'.join(two), 'RESULT: REFUSE\n')) == 'REFUSED: gate receipt')
check('a receipt of another file is refused', refused(doc('c.md', '\n'.join(two), digest='1' * 64)) == 'REFUSED: gate receipt')
check('a document without a job is refused', refused(doc('d.md', 'nothing\n')) == 'REFUSED: the document names no job of this queue')
script, named = R.build(*good)
check('exactly the named jobs are released', sorted((t, x) for t, x, _ in named) == [('certificate_s06', 'gpu0'), ('certificate_s06', 'gpu1'), ('formal_s06', 'gpu1')])
root = W / 'host'
(root / 'chain_r1/state').mkdir(parents=True)
(root / 'chain_r1/QUEUE_S06.json').write_bytes((R.H / 'QUEUE_S06.json').read_bytes())
P = q['state'].rsplit('/chain_r1', 1)[0]
local = script.decode('utf-8').replace(P, root.resolve().as_posix()).replace('sleep 130', 'sleep 0').splitlines(True)
(W / 'run.sh').write_bytes(''.join(local[1:]).encode('utf-8'))
run = lambda: subprocess.run([BASH, str(W / 'run.sh')], capture_output=True, text=True, encoding='utf-8', errors='replace')
a = run()
files = {p.name: p for p in (root / 'release').iterdir()}
body = {n: json.loads(p.read_bytes()) for n, p in files.items() if n.endswith('.json')}
d = [p for n, p in files.items() if not n.endswith('.json')]
check('the script places the document and the three release files', a.returncode == 0 and 'RELEASE_PLACED' in a.stdout and len(body) == 3 and len(d) == 1 and hashlib.sha256(d[0].read_bytes()).hexdigest() == good[1], a.stderr[-300:])


def lane_accepts(v):
    """The rule of chain118.Lane.released on these files."""
    r = body[v['release'].rsplit('/', 1)[1]]
    text = (root / 'release' / r['release_doc']).read_bytes()
    return r['schema'] == 'cl829-mtr-ledger-release-v1' and r['job_core_sha256'] == v['job_core_sha256'] and hashlib.sha256(text).hexdigest() == r['release_doc_sha256'] and v['job_sha256'].encode() in text


check('the lane rule accepts each of the three', all(lane_accepts(jobs[k]) for k in (('formal_s06', 'gpu1'), ('certificate_s06', 'gpu1'), ('certificate_s06', 'gpu0'))))
check('a second run overwrites nothing and stops', run().returncode != 0 and all(json.loads(files[n].read_bytes()) == body[n] for n in body))
print('PLACE_RELEASE %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
