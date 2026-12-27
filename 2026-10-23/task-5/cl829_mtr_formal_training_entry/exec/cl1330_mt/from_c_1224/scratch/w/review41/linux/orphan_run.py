"""The parent dies after it started seed 06 and before the seed has its access record; the same line is given again at once.
Afterwards the line is given until everything is done."""
import hashlib, json, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'rehearsal')]
import issue41
k = 1
while (HERE / ('orphan_%02d' % k)).exists():
    k += 1
here = HERE / ('orphan_%02d' % k)
here.mkdir()
hooks = Q / 'rehearsal/hooks41.py'
parts = json.loads((HERE.parents[1] / 'run41/v2/varied_ppp/parts.json').read_bytes())
note = here / 'opened_labels.txt'
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='orphan', rehearsal=dict(root=str(HERE.parents[1]), files='disk',
    module=dict(path=str(hooks), sha256=hashlib.sha256(hooks.read_bytes()).hexdigest()), args=dict(faults={}, generated='none', note=str(note))))
line = [sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'all']
a = here / 'root/admin'
p = subprocess.Popen(line, stdout=subprocess.PIPE)
while json.loads(p.stdout.readline())['step'] != '20261006':
    pass
p.kill(); p.wait()
print('parent killed; access record there:', (a / 'ACCESS_20261006.jsonl').exists())
for n in range(2, 6):
    r = subprocess.run(line, capture_output=True)
    print('call', n, 'exit', r.returncode, [(x.get('step'), x.get('state'), x.get('rc', x.get('category'))) for x in map(json.loads, r.stdout.splitlines())])
    if not r.returncode:
        break
    t = time.time()
    while not (a / 'HANDED_20261006.json').exists() and time.time() - t < 60:
        time.sleep(.2)
for q in sorted(a.glob('20261006_*.out')):
    print(q.name, [(json.loads(x)['state'], json.loads(x).get('category')) for x in q.read_text().splitlines()])
seen = note.read_text().splitlines()
print('label files opened', len(seen), 'different', len(set(seen)))
print(sorted(x.name for x in (here / 'root/records_20261006').iterdir()))
