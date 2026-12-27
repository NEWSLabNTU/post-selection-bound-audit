"""mode 'real' through parent41.py as processes, on varied_ppp (all files on disk). Constants of the place are patched in a copy of the code, nothing else;
the release has no 'rehearsal' key, so no module can be loaded. Then the records are compared with those of run41's plain_17."""
import json, os, shutil, socket, subprocess, sys, time
from pathlib import Path
C = Path(__file__).resolve().parent
W = C.parents[1]
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
new = C / 'copy_real'
if not new.exists():
    shutil.copytree(C / 'copy/code', new / 'code'); shutil.copytree(C / 'copy/rehearsal', new / 'rehearsal')
    def edit(name, *pairs):
        p = new / 'code' / name; t = p.read_text('utf-8')
        for a, b in pairs:
            assert t.count(a) == 1, (name, a); t = t.replace(a, b)
        p.write_text(t, 'utf-8', newline='\n')
    scenes = len(Path(parts['inputs']['stage']['path']).read_bytes().splitlines())
    edit('release41.py', ("HOST, UID, COUNTS = 'newslab-server-241', 1000090, [5858, 3150786, 148468]", 'HOST, UID, COUNTS = %r, 0, %r' % (socket.gethostname(), parts['counts'])),
         ("need(POSIX and d['host'] == HOST", "need(d['host'] == HOST"), ('used = data(d, real, inputs)', 'used = data(d, False, inputs)'),
         ("ATTACHED = {'womd-converted': the_first_read}", "ATTACHED = {'made-up': label_entry}"))
    edit('prelabel41.py', ('SCENES = 5867 ', 'SCENES = %d ' % scenes))
    edit('labels41.py', ("and (kind != 'made-up' or rel.mode == 'made-up')", ''))
sys.path[:0] = [str(new / 'rehearsal'), str(new / 'code')]
import issue41
here = C / sys.argv[1]; here.mkdir(mode=0o700); root = here / 'root'
rel, sha = issue41.issue(here / 'issue', new / 'code', parts, root=str(root), mode='real', run='real', rehearsal=issue41.DROP)
print('rehearsal' in json.loads(rel.read_bytes()), json.loads(rel.read_bytes())['mode'])
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP') if k in os.environ}
J = lambda p: json.loads(p.read_bytes())
for s in ('check', 'prelabel', '20261006', 'all', 'check'):
    t = time.time(); p = subprocess.run([sys.executable, '-B', '-s', str(new / 'code/parent41.py'), str(rel), sha, s], capture_output=True, env=env)
    print(s, 'rc', p.returncode, '%.0f s' % (time.time() - t), json.loads(p.stdout.splitlines()[-1]).get('state'), p.stderr.decode()[-200:], flush=True)
    if p.returncode: sys.exit(1)
B = W / 'run41/v2/plain_17/root'
for s in ('20261006', '20261007', '20261008'):
    a, b = (J(x / 'admin' / ('HANDED_%s.json' % s)) for x in (root, B))
    k = J(root / 'admin' / ('CHECK_%s_01.json' % s))['out'].split('\n')
    print(s, a['acceptance'], a['judged'], a['open'], k[0].strip(), '|', k[-2].strip(), '| receipts as plain_17:', a['handed']['receipts'] == b['handed']['receipts'], len(b['handed']['receipts']))
print('joint', J(root / 'admin/JOINT_step_01.json')['acceptance'])
