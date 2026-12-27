"""The parent is killed while the seed reads; what look41 says once the seed has handed over, with a process list as Linux would give it (nothing of ours there)."""
import json, os, subprocess, sys, time
from pathlib import Path
C = Path(__file__).resolve().parent; V = C.parents[1] / 'run41/v2'
sys.path[:0] = [str(C / 'rehearsal'), str(C / 'code'), str(C / 'watch')]
import issue41, look41
here = C / 'runs' / sys.argv[1]; here.mkdir(mode=0o700); root = here / 'root'; a = root / 'admin'
parts = json.loads((V / 'varied_ppp/parts.json').read_bytes())
rel, pin = issue41.issue(here / 'issue', C / 'code', parts, root=str(root), run='g', rehearsal=dict(root=str(V.parents[1]), files='disk', module='none', args={}))
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'PYTHONPATH') if k in os.environ}
go = lambda s: subprocess.Popen([sys.executable, '-B', '-s', str(C / 'code/parent41.py'), str(rel), pin, s], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
p = go('prelabel'); p.communicate(); print('prelabel', p.returncode)
p = go('20261006')
while not (a / 'ACCESS_20261006.jsonl').exists(): time.sleep(.05)
p.kill(); p.wait()
while not (a / 'HANDED_20261006.json').exists(): time.sleep(.3)
time.sleep(2)
p = go('20261006'); out, _ = p.communicate(); print('again', p.returncode, out.decode().splitlines()[-2:])
print([x.name for x in a.glob('EXIT_20261006*')], json.loads((a / 'HANDED_20261006.json').read_bytes())['closed'])
look41.processes = lambda: set()
print('look41 exit', look41.main(root))
