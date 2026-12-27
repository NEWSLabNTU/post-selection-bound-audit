"""The closing order can be put once: the last STATE changes behind it. Live, real parent41.py, made-up data, spare_root in use."""
from common_t import *
import hashlib
Q = HERE.parents[2] / 'first_read_final'
O = out_dir('live3')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code'), str(Q.parent / 'first_read_fields')]
import issue41
H = lambda b: hashlib.sha256(b).hexdigest()
hooks = Q / 'rehearsal/hooks41.py'
spare = O / 'spare'
spare.mkdir()
release, sha = issue41.issue(O / 'issue', Q / 'code', J(BASE / 'varied_ppp/parts.json'), root=str(O / 'root'), spare_root=str(spare), run='live3', poll_seconds=.5, rehearsal=dict(
    root=str(HERE.parents[1]), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults={'seed_20261006': ['lasting', 'die']}, generated='none', note=str(O / 'opened.txt'))))
root = O / 'root'


def give(step):
    p = subprocess.run([PY, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, step], capture_output=True, text=True)
    print('P', step, 'rc', p.returncode, '|', p.stdout.strip().splitlines()[-1][:200], flush=True)


def own(text, n=[0]):
    n[0] += 1
    p = O / ('own%d.txt' % n[0])
    p.write_text('2026-12-24 03:%02d\n%s' % (n[0], text), 'utf-8')
    return p


give('prelabel')
p = subprocess.Popen([PY, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, '20261006'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
while not (root / 'admin/HOLD_20261006_01.json').exists():
    time.sleep(.2)
time.sleep(.5)
answer(root, 'HOLD_20261006_01.json', 'accept', 'owner', own('20261006 accept'))
p.communicate()
print('P 20261006 rc', p.returncode)
state = lambda: max((root / 'admin').glob('STATE_20261006_*.json'), key=lambda q: int(q.stem.split('_')[2])).name
os.rename(spare / 'live3', O / 'the_disk')
print('the spare disk is away; an empty folder stands at spare_root')
give('20261006')
print('  ', state(), look41.words(max((root / 'admin').glob('20261006_*.out')))[:1])
answer(root, state(), 'accept', 'owner', own('20261006 accept'))
os.rename(spare / 'live3', O / 'the_empty_one') if (spare / 'live3').exists() else None
os.rename(O / 'the_disk', spare / 'live3')
print('the disk is back before the line is given again')
give('20261006')
print('  ', state(), look41.words(max((root / 'admin').glob('20261006_*.out')))[:1])
answer(root, state(), 'accept', 'owner', own('20261006 accept'))
give('20261006')
print('HANDED', (root / 'admin/HANDED_20261006.json').exists())
