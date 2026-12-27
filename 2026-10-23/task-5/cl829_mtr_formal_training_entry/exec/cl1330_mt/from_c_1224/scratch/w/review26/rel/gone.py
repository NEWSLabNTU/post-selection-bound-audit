"""The parent of 06 ends (its terminal is gone) while 06 reads; 06 finishes by itself; the line is given again. Is there an EXIT file for the look?"""
import json, os, subprocess, sys, time
from pathlib import Path
C = Path(__file__).resolve().parent; W = C.parents[1]
sys.path[:0] = [str(C / 'copy/rehearsal'), str(C / 'copy/code')]
import issue41
here = C / sys.argv[1]; here.mkdir(mode=0o700); root = here / 'root'; a = root / 'admin'
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
rel, sha = issue41.issue(here / 'issue', C / 'copy/code', parts, root=str(root), run='gone', rehearsal=dict(root=str(W), files='disk', module='none', args={}))
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP') if k in os.environ}
go = lambda s: subprocess.Popen([sys.executable, '-B', '-s', str(C / 'copy/code/parent41.py'), str(rel), sha, s], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
def told(p):
    out, _ = p.communicate(); return p.returncode, [(x.get('state'), x.get('category')) for x in map(json.loads, out.decode().splitlines())]
print('prelabel', told(go('prelabel')))
p = go('20261006')
while not (a / 'ACCESS_20261006.jsonl').exists(): time.sleep(.05)
p.kill(); p.wait(); print('parent of 06 gone after the access record')
print('given again at once', told(go('20261006')))
while not (a / 'HANDED_20261006.json').exists(): time.sleep(.3)
time.sleep(1.5)
print('given again later', told(go('20261006')), 'EXIT files of 06:', [q.name for q in a.glob('EXIT_20261006_*')])
