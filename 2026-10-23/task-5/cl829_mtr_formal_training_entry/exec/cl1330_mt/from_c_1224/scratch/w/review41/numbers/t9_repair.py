"""My copy of the code folder with one changed place in seed41.py: a person may also accept at records_open. Same lasting fault as t8.
Usage: t9_repair.py"""
import hashlib, json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
Q = HERE / 'copy'
W = HERE.parents[1]
p = Q / 'code/seed41.py'
text = p.read_text('utf-8')
old1 = "x = self.wait('records_open', ('finish', 'end'), open="
new1 = "x = self.wait('records_open', ('finish', 'accept', 'end'), open="
old2 = """                    if x['action'] == 'end':
                        return 20
            try:
                rc, why = self.accept(), 'none'"""
new2 = """                    if x['action'] == 'end':
                        return 20
                    if x['action'] == 'accept':
                        break
            try:
                rc, why = self.accept(), 'none'"""
if new1 not in text:
    assert text.count(old1) == text.count(old2) == 1
    p.write_text(text.replace(old1, new1).replace(old2, new2), 'utf-8', newline='\n')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41, run41
run41.Q = Q
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
sid = json.loads(Path(parts['inputs']['input']['path']).read_bytes())['windows'][9]['meta']['window_id']
k = 1
while (HERE / ('repair_%02d' % k)).exists():
    k += 1
here = HERE / ('repair_%02d' % k)
here.mkdir()
hook = HERE / 'lasting_hook.py'
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='lasting', rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hook), sha256=hashlib.sha256(hook.read_bytes()).hexdigest()), args=dict(sid=sid)))
root, t = here / 'root', time.time()
code, said, err, _ = run41.play(root, run41.entry(release, sha, 'all'), {'20261006': ['accept', 'accept']})
print('all exit %s %.0f s' % (code, time.time() - t), [{k: x[k] for k in ('step', 'state', 'rc', 'category') if k in x} for x in said][-4:], err[-300:])
for p in sorted((root / 'admin').glob('HANDED*')):
    x = json.loads(p.read_bytes())
    print(p.name, 'acceptance', x['acceptance'], 'judged', x['judged'] != 'none')
for p in sorted((root / 'admin').glob('JOINT_step*')):
    x = json.loads(p.read_bytes())
    print(p.name, 'status', x['status'], x['note'], 'acceptance', x['acceptance'], sorted(x['pins']))
    print('\n'.join('   ' + y for y in x['out'].splitlines() if y.startswith('ABSENT') or y.isupper())[:900])
