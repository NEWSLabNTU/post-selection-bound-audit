"""One supplementary analysis that fails for good: what can the person at the hold do, and what is left? Usage: t8_lasting.py"""
import hashlib, json, sys, time
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w').resolve()
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41, run41
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
sid = json.loads(Path(parts['inputs']['input']['path']).read_bytes())['windows'][9]['meta']['window_id']
k = 1
while (HERE / ('lasting_%02d' % k)).exists():
    k += 1
here = HERE / ('lasting_%02d' % k)
here.mkdir()
hook = HERE / 'lasting_hook.py'
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='lasting', rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hook), sha256=hashlib.sha256(hook.read_bytes()).hexdigest()), args=dict(sid=sid)))
root, t = here / 'root', time.time()
for step, orders in (('prelabel', {}), ('20261006', {'20261006': ['finish', 'end']}), ('20261007', {}), ('joint', {}), ('all', {})):
    code, said, err, _ = run41.play(root, run41.entry(release, sha, step), orders)
    print('step %-9s exit %s %.0f s %s' % (step, code, time.time() - t, [{k: x[k] for k in ('step', 'state', 'rc', 'category') if k in x} for x in said][-2:]), flush=True)
for p in sorted((root / 'admin').glob('HOLD_*')):
    x = json.loads(p.read_bytes())
    print(p.name, x['state'], 'open', x['open'], 'allowed', x['allowed'])
print('sealed records of 06:', sorted(p.name for f in (root / 'records_20261006').iterdir() for p in f.iterdir()))
print('access of 06', (root / 'admin/ACCESS_20261006.jsonl').exists(), 'handed', (root / 'admin/HANDED_20261006.json').exists(), 'access of 07', (root / 'admin/ACCESS_20261007.jsonl').exists())
for p in sorted((root / 'admin').glob('2026*.out')) + sorted((root / 'admin').glob('joint*.out')):
    print(p.name, p.read_text('utf-8').splitlines()[-1][:300])
