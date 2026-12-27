"""Usage: gap_run.py TERM|INT [repaired]      prelabel, seed 06, seed 06 again"""
import hashlib, json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'rehearsal')]
import shutil
code = Q / 'code'
if sys.argv[2:] == ['repaired']:
    code = HERE / 'code_repaired'
    if not code.exists():
        shutil.copytree(Q / 'code', code)
        q = code / 'seed41.py'
        x = q.read_text('utf-8')
        loop = '''            for s in ('SIGHUP', 'SIGINT', 'SIGTERM'):
                if hasattr(signal, s):
                    signal.signal(getattr(signal, s), signal.SIG_IGN)
'''
        first = '''            source = labels41.attach(r.rel, src.files, self.seed)
'''
        assert x.count(loop) == x.count(first) == 1
        q.write_text(x.replace(loop, '').replace(first, first + loop), 'utf-8', newline='\n')
    sys.path.insert(0, str(code))
    import release41
import issue41
k = 1
while (HERE / ('gap_%02d' % k)).exists():
    k += 1
here = HERE / ('gap_%02d' % k)
here.mkdir()
m = HERE / 'gap_module.py'
parts = json.loads((HERE.parents[1] / 'run41/v2/varied_ppp/parts.json').read_bytes())
release, sha = issue41.issue(here / 'issue', code, parts, root=str(here / 'root'), run='gap', rehearsal=dict(root=str(HERE.parents[1]), files='disk',
    module=dict(path=str(m), sha256=hashlib.sha256(m.read_bytes()).hexdigest()), args=dict(how=sys.argv[1], note=str(here / 'opened.txt'))))
for n, what in enumerate(('prelabel', '20261006', '20261006')):
    r = subprocess.run([sys.executable, '-B', '-s', str(code / 'parent41.py'), str(release), sha, what], capture_output=True)
    x = json.loads(r.stdout.splitlines()[-1])
    print(sys.argv[1], 'call', n, '-> exit', r.returncode, '|', {i: x.get(i) for i in ('step', 'state', 'category', 'rc')})
a = here / 'root/admin'
print('  the seed said:', [json.loads(x)['state'] for x in (a / '20261006_01.out').read_text().splitlines()])
print('  ACCESS there:', (a / 'ACCESS_20261006.jsonl').exists(), '| label source opened:', (here / 'opened.txt').exists())
