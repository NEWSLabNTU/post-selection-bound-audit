"""The closing after a death, called through seed41.close() on copies of made-up runs (no release check, no label), and three calls with stand-ins. Usage: try2.py <new folder name>"""
import json
import shutil
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS

sys.dont_write_bytecode = True
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
OUT = Path(__file__).resolve().parent / sys.argv[1]
OUT.mkdir()
sys.path[:0] = [str(Q / 'code')]
import common41 as c
import labels41
import seed41
import store41
J = lambda p: json.loads(Path(p).read_bytes())
S = 20261006


def dead(run, name, states):
    """The run as it stood when the process of 06 had died: no later start, no CHECK, no order for a closing, only the first <states> STATE files."""
    old, new = V / run / 'root', OUT / name / 'root'
    for k in ('admin', 'orders', 'records_20261006'):
        shutil.copytree(old / k, new / k, ignore=lambda d, names: [n for n in names if n.startswith(('START_20261007', 'START_20261008', 'EXIT_20261007', 'EXIT_20261008', 'HANDED', 'CHECK', 'START_joint', 'EXIT_joint', 'JOINT', 'ORDER_20261006_close', 'LOCK', 'ALIVE'))
                                                                      or n.startswith('STATE_20261006_') and int(n[15:17]) > states])
    for p in (new / 'admin').glob('STATE_20261006_*.json'):      # its folders now lie in the copy
        x = J(p)
        x['folders'] = [str(new / Path(f).relative_to(old)) for f in x['folders']]
        p.write_bytes(store41.wire(x))
    doc = J(new / 'admin/RELEASE.json')
    return new, NS(doc=dict(doc, root=str(new)), sha=J(new / 'admin/PRELABEL_20261006.json')['release'], mode='made-up', free=False)


def close(rel):
    try:
        return seed41.close(rel, S)
    except Exception as e:
        return str(e) or type(e).__name__


def answer(new, state, words):
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(Q / 'watch/answer41.py'), str(new), state, 'accept', 'owner', str(words)], capture_output=True, text=True, encoding='utf-8')
    return r.returncode, (r.stdout or r.stderr).splitlines()[-1][-110:]


states = lambda new: sorted(p.name for p in (new / 'admin').glob('STATE_20261006_*.json'))
words = OUT / 'words.txt'
words.write_text('20261006 accept', 'utf-8')
newest = lambda case: sorted(p.name for p in V.glob(case + '_[0-9]*') if (p / 'root/admin/HANDED_20261006.json').exists())[-1]

for case, n in (('differs', 1), ('waits', 1), ('broken', 1), ('asks_late', 2)):
    new, rel = dead(newest(case), case + '_order_first', n)
    print('##', case, 'accept first, then the line; states', states(new))
    print('   accept', answer(new, states(new)[-1], words))
    print('   the line ->', close(rel), states(new))
    print('   accept on the last state ->', answer(new, states(new)[-1], words))
    print('   the line again ->', close(rel), '| handed', (new / 'admin/HANDED_20261006.json').exists())
    new, rel = dead(newest(case), case + '_line_first', n)
    print('##', case, 'the line first; states', states(new))
    print('   the line ->', close(rel), states(new))
    print('   accept on the last state ->', answer(new, states(new)[-1], words))
    print('   the line again ->', close(rel), '| handed', (new / 'admin/HANDED_20261006.json').exists())
new, rel = dead(newest('c_pass'), 'c_pass', 0)
print('## c_pass, died while C was read; states', states(new))
print('   accept before the line ->', answer(new, 'STATE_20261006_01.json', words))
new, rel = dead(newest('whole'), 'whole', 1)
print('## whole: nothing open; the line alone ->', close(rel), '| judged', J(new / 'admin/HANDED_20261006.json')['judged'])

# 13  a scene file that cannot be read
x = object.__new__(labels41.Converted)
x.asked, x.used, x.wrong, x.pauses, x.fit, x.TRIES, x.told = [dict(scenario_id='a'), dict(scenario_id='b')], [], {}, 60, dict(read_again=0), 2, lambda: None
x.PAUSE_S = 0


def window(r):
    store41.need(r['scenario_id'] != 'a', 'file_unreadable')
    return 1, 2


x.window = window
try:
    list(x.scan(x.asked))
except Exception as e:
    print('## 13 fault', c.fault(e)['category'], c.fault(e)['where'][-2:], '| windows', x.wrong)
src = (Q / 'code/labels41.py').read_text('utf-8').splitlines()
print('   labels41.py line 262:', src[261].strip())


# 14  the stage broke off, the one given again seals another F and its C breaks off, or its gate fails
def play(out):
    asked, script, tries = [], iter(('stage', 'accept', 'accept', 'accept')), []
    s = object.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.folders, s.differs = NS(spare=None), S, 0, [], []
    s.truth = NS(opened=True, scanned=[], source=NS(wrong={}))

    def stage():
        tries.append(1)
        s.folders = ['stage_%02d' % len(tries)]
        if len(tries) == 1:
            raise MemoryError('made-up')
        return out

    def wait(state, allowed, **more):
        asked.append((state, more.get('counts', '-')))
        return dict(action=next(script))
    s.stage, s.wait, s.note = stage, wait, lambda o: None
    keep = seed41.sealed, seed41.unlike, seed41.staged.unfinished, seed41.acceptance

    class Stop(BaseException):
        pass

    def acceptance(*a):
        raise SystemExit
    seed41.sealed, seed41.unlike, seed41.staged.unfinished = (lambda f: {}), (lambda a, b: ['F']), (lambda o: [])
    seed41.acceptance = lambda *a: 0
    s.state = lambda o: (_ for _ in ()).throw(Stop())
    try:
        s.run()
    except Stop:
        pass
    finally:
        seed41.sealed, seed41.unlike, seed41.staged.unfinished, seed41.acceptance = keep
    return asked


print('## 14 C breaks off in the stage given again:', play(NS(receipts={'F': 'x', 'F_product': 'x'}, failure='OSError', failure_at=dict(kind='OSError', word='none', where=[]), unrecorded={})))
print('## 14 the gate failed, no C at all:       ', play(NS(receipts={'F': 'x', 'F_product': 'x'}, failure=None, failure_at=None, unrecorded={})))
