"""Single questions to the release check, in process."""
from base import *
import copy, shutil
import common41 as c, release41 as r, store41
from store41 import Refused
import parent41
here = folder('probes')


def ask(rel, pin, f=lambda p, s: c.release(p, s)):
    try:
        return f(rel, pin) and 'accepted'
    except Exception as e:
        return 'refused %s %s' % (type(e).__name__, e if isinstance(e, Refused) else '')


# 1 the rehearsal root
for name in ('C:\\', 'C:\\Users'):
    rel, pin = release(here, rehearsal=lambda x: dict(x, root=name)) if False else issue41.issue(here / 'issue', Q / 'code', PARTS, rehearsal=dict(root=name, files='disk', module='none', args={}))
    print('rehearsal.root =', name, ask(rel, pin))
# 2 label file outside a narrow rehearsal root, by name and by '..'
for p in ('D:\\labels\\real.npz', str(W) + '\\..\\x.npz', str(W) + 'x\\real.npz'):
    lab = copy.deepcopy(PARTS['labels'])
    lab['seeds']['20261006']['truth']['path'] = p
    rel, pin = issue41.issue(here / 'issue', Q / 'code', PARTS, labels=lab, rehearsal=dict(root=str(W), files='disk', module='none', args={}))
    print('label path', p, ask(rel, pin))
# 3 run root, spare, ledgers outside
rel, pin = release(here, root='D:\\Codex\\x_root')
print('run root outside', ask(rel, pin))
rel, pin = release(here, spare_root='D:\\Codex')
print('spare outside', ask(rel, pin))
# 4 receipts of the ledgers exchanged between seeds and arms
led = copy.deepcopy(PARTS['ledgers'])
a, b = led['20261006'], led['20261007']
a['F']['receipt'], b['C']['receipt'] = b['C']['receipt'], a['F']['receipt']
a['O']['closed'], b['O_CERT']['closed'] = b['O_CERT']['closed'], a['O']['closed']
rel, pin = release(here, ledgers=led)
print('receipts and closings exchanged', ask(rel, pin))
# 5 run root inside the code folder (a copy of it)
code = here / 'code'
shutil.copytree(Q / 'code', code)
rel, pin = release(here, code=code, root=str(code / 'run'))
f = lambda p, s: r.check(p, s, now_ns=time.time_ns(), code_root=code, host=__import__('socket').gethostname(), uid=0, interpreter=Path(sys.executable))
print('run root inside code_root', ask(rel, pin, f))
# 6 spare root folder gone after the run was made
sp = here / 'spare'
sp.mkdir()
rel, pin = release(here, spare_root=str(sp), root=str(here / 'root6'))
d = c.release(rel, pin)
parent41.prepare(d, rel)
print('with spare, prepared', ask(rel, pin))
os.rename(sp, here / 'spare_gone')
print('spare disk gone, a later seed', ask(rel, pin), '| the joint step', ask(rel, pin, lambda p, s: c.release(p, s, labels_ahead=False)))
# 7 a page touched, then one byte more
page = Path(json.loads(rel.read_bytes())['owner_ruling']['path'])
os.rename(here / 'spare_gone', sp)
os.utime(page)
print('ruling touched', ask(rel, pin))
with page.open('ab') as f_:
    f_.write(b'\n')
print('ruling with one more empty line', ask(rel, pin), '| the joint step', ask(rel, pin, lambda p, s: c.release(p, s, labels_ahead=False)))
