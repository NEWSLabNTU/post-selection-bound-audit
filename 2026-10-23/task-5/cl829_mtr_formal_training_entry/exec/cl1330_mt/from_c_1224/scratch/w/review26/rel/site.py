"""The order of supplement section 1, one command per step, with no hooks module: check, prelabel, 20261006, the look, all, all, check.
site.py <copy folder with code and rehearsal> <new folder below w> <parts.json>  : prints exit codes, last line of each step, and the four looks"""
import json, subprocess, sys, time, os
from pathlib import Path
Q, here, parts = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), json.loads(Path(sys.argv[3]).read_bytes())
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w').resolve()
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
here.mkdir(mode=0o700)
root = here / 'root'
rel, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(root), run='site', rehearsal=dict(root=str(W), files='disk', module='none', args={}))
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP') if k in os.environ}
def step(s):
    t = time.time()
    p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(rel), sha, s], capture_output=True, env=env)
    said = [json.loads(x) for x in p.stdout.decode().splitlines()]
    print('%-9s rc %d %5.1f s' % (s, p.returncode, time.time() - t), [(x.get('step'), x.get('state'), x.get('category')) for x in said], p.stderr.decode()[-300:], flush=True)
def look(s):
    a = root / 'admin'
    J = lambda q: json.loads(q.read_bytes())
    e, k, h = sorted(a.glob('EXIT_%s_*.json' % s))[-1], sorted(a.glob('CHECK_%s_*.json' % s))[-1], J(a / ('HANDED_%s.json' % s))
    out = J(k)['out'].split('\n')
    print('look', s, 'EXIT rc', J(e)['rc'], '| CHECK first', repr(out[0]), 'last', repr(out[-2]), '| HANDED', h['acceptance'], h['judged'], h['open'], flush=True)
step('check'); print('root exists after check:', root.exists())
step('all') if 'first_all' in sys.argv else None
step('20261006'); step('prelabel'); step('20261007')
step('20261006'); look('20261006'); step('20261006'); step('check')
step('all'); look('20261007'); look('20261008'); step('all'); step('check')
print(sorted(p.name for p in (root / 'admin').iterdir()))
