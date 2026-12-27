"""The watch instruction walked with its own tools on a made-up run: the parent is started in the order and, where there is a bash, with the very lines the instruction gives;
look41.py is the only thing that says what has happened, answer41.py the only thing that answers. Test only.
Usage: watch_try42.py <base of run41.py, or a folder with generated.json> <WATCH...md> night
night   06 alone, C breaks off, stage by the session; then all: one analysis of 07 never succeeds, accept, check, accept; 08 the same and dies; its closing asks, accept on the last STATE; joint
No process is ended from outside: 08 ends itself. The cases of a parent or a seed that is gone are in test_watch41.py, records/state25.py and state26.py."""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import run41 as t
from run41 import H, J, Q, check

BASE, TEXT, WHAT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).read_text('utf-8'), sys.argv[3]
POSIX = os.name == 'posix'
FAULTS = dict(night={'seed_20261006': ['C_breaks:1'], 'seed_20261007': ['lasting'], 'seed_20261008': ['lasting', 'die']})[WHAT]
made = J(BASE / 'generated.json') if (BASE / 'generated.json').exists() else 'none'
parts, k = t.data(BASE, 'ppp'), 1
while (BASE / ('watch_%s_%02d' % (WHAT, k))).exists():
    k += 1
here = BASE / ('watch_%s_%02d' % (WHAT, k))
here.mkdir(mode=0o700)
root, hooks, said = here / 'root', HERE / 'hooks41.py', here / 'parent.txt'
release, sha = t.issue41.issue(here / 'issue', Q / 'code', parts, root=str(root), run='watch', expires_ns=time.time_ns() + 172800 * 10 ** 9, rehearsal=dict(
    root=str(BASE), files='disk' if made == 'none' else 'generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults=FAULTS, generated=made, note=str(here / 'opened_labels.txt'))))
line, = re.findall(r'^P\(\) \{.*\}$', TEXT, re.M)        # as it stands in the instruction, the places filled
bind, = re.findall(r'^taskset -pc [0-9,]+ \$\$$', TEXT, re.M)   # the line before it, as it stands
EIGHT = (9, 10, 12, 13, 14, 19, 20, 23)                      # the owner's words of 12-24 10:49, core by core
assert tuple(int(k) for k in bind.split()[2].split(',')) == EIGHT
for a, b in (('<python>', sys.executable), ('<程序目录>', str(Q / 'code')), ('<放行件的 SHA-256>', sha), ('<放行件>', str(release)), ('/home/thsxw/mtr_womd_first_read_run1/parent.txt', str(said))):
    assert a in line
    line = line.replace(a, b)
ENV = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME') if k in os.environ}


def give(step):
    """One line of the instruction, in the background; the shell and what it starts are a group of their own."""
    if POSIX:
        return subprocess.Popen(['bash', '-c', bind + '\n' + line + '\nP "$1"', 'P', step], stdout=subprocess.DEVNULL, env=ENV, start_new_session=True)
    f = open(said, 'ab')
    return subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, step], stdout=f, stderr=f, env=ENV)


def over(step, p):
    """Waits for the line and gives the code of the parent, as it stands in parent.txt."""
    p.wait()
    return int(said.read_text('utf-8').splitlines()[-1].split(step + ' rc ')[1]) if POSIX else p.returncode


def tool(name, *a):
    r = subprocess.run([sys.executable, '-B', '-s', str(Q / 'watch' / name), str(root), *map(str, a)], capture_output=True, text=True, encoding='utf-8', env=ENV)
    return r.returncode, r.stdout + r.stderr


def look(stay, *more):
    """As the instruction says: the next look follows at once, until something is to be reported or nothing runs any more."""
    n, t0 = 0, time.time()
    while True:
        rc, out = tool('look41.py', stay, *more)
        n += 1
        if rc or 'no step is running' in out or time.time() - t0 > 600:
            print('       look %d times, %.0f s, exit %d' % (n, time.time() - t0, rc), '|', out.strip().splitlines()[-1], flush=True)
            return rc, out


def owner(text):
    """The words as the instruction wants them saved: the time they came, then what was said, nothing added."""
    owner.n = getattr(owner, 'n', 0) + 1
    p = here / ('owner_%d.txt' % owner.n)
    p.write_text(time.strftime('%F %T') + '\n' + text + '\n', 'utf-8')
    return p


def last(kind, seed):
    return max((root / 'admin').glob('%s_%s_*.json' % (kind, seed)), key=lambda p: int(p.stem.split('_')[2])).name


def why(seed):
    return J(root / 'admin' / last('HOLD', seed))['state']


print('==', WHAT, here, flush=True)
if WHAT == 'night':
    check('check, then prelabel', (over('check', give('check')), over('prelabel', give('prelabel'))), (0, 0))
    check('the label-free pass is over: nothing to report', (lambda x: (x[0], 'no step is running; the joint step is not done' in x[1]))(look(5)), (0, True))
    p = give('20261006')
    while not (root / 'admin/START_20261006_01.json').exists():
        time.sleep(.1)
    if POSIX:
        who = J(root / 'admin/START_20261006_01.json')['parent']
        cores = lambda q: tuple(k for z in re.search(r'Cpus_allowed_list:\s*(\S+)', Path('/proc/%s/status' % q).read_text())[1].split(',') for k in range(int(z.split('-')[0]), int(z.split('-')[-1]) + 1))
        kids = Path('/proc/%s/task/%s/children' % (who, who)).read_text().split()
        check('the parent and the step run on the cores of the first line', (cores(who), sorted({cores(q) for q in kids})), (EIGHT, [EIGHT]))
    rc, out = look(60)
    check('06 asks about C: the look comes back by itself', (rc, why('20261006'), 'stage: this session, at once, only once' in out, 'accept: ONLY THE OWNER' in out), (3, 'C_failed', True, True))
    check('stage by the session', tool('answer41.py', last('HOLD', '20261006'), 'stage', 'session')[0], 0)
    rc, out = look(60)
    check('06 is over and the four points hold', (over('20261006', p), rc, 'seed 20261006: EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes -> the next seed may start' in out), (0, 0, True))
    p = give('all')
    while not (root / 'admin/START_20261007_01.json').exists():
        time.sleep(.1)
    rc, out = look(60, 'all')
    check('07: one analysis stays open', (rc, why('20261007')), (3, 'records_open'))
    check("the owner says '07 accept': not taken", tool('answer41.py', last('HOLD', '20261007'), 'accept', 'owner', owner('07 accept'))[0], 1)
    word = owner('20261007 accept')
    check("the owner says '20261007 accept'", tool('answer41.py', last('HOLD', '20261007'), 'accept', 'owner', word)[0], 0)
    rc, out = look(60, 'all')
    check('it stops a second time, as the instruction says', (rc, why('20261007')), (3, 'acceptance_refused'))
    check('the words of the first question', tool('answer41.py', last('HOLD', '20261007'), 'accept', 'owner', word)[0], 1)
    check('check by the session', tool('answer41.py', last('HOLD', '20261007'), 'check', 'session')[0], 0)
    rc, out = look(60, 'all')
    check('still refused', (rc, why('20261007'), last('HOLD', '20261007')), (3, 'acceptance_refused', 'HOLD_20261007_03.json'))
    check('check by the session, a second time', tool('answer41.py', last('HOLD', '20261007'), 'check', 'session')[0], 1)
    time.sleep(1)
    check('words of its own', tool('answer41.py', last('HOLD', '20261007'), 'accept', 'owner', owner('20261007 accept'))[0], 0)
    rc, out = look(60, 'all')
    check('07 is handed over as judged, or 08 already asks', (rc in (7, 3), 'STOP, REPORT TO THE OWNER' in out), (True, True))
    while rc != 3:
        rc, out = look(60, 'all', '20261007')
    check('08, watched on after the owner has ruled on 07: one analysis stays open', (rc, why('20261008'), 'THE OWNER HAS RULED ON IT' in tool('look41.py', 0, 'all', '20261007')[1]), (3, 'records_open', True))
    check('accept', tool('answer41.py', last('HOLD', '20261008'), 'accept', 'owner', owner('20261008 accept'))[0], 0)
    rc, out = look(60, 'all', '20261007')
    code = over('all', p)
    check('08 dies: reported, not spent, and what to do', (rc, code != 0, 'seed 20261008: its process is gone without a hand-over; F_product is sealed, so it is not spent. Give the line of the parent for this seed' in out), (4, True, True))
    time.sleep(1)
    early = owner('20261008 accept')
    rc, out = tool('answer41.py', last('STATE', '20261008'), 'accept', 'owner', early)
    check('accept before the closing has asked: not taken', (rc, 'give_the_line_of_the_parent_for_this_seed_first' in out, (root / 'orders/ORDER_20261008_close.json').exists()), (1, True, False))
    check('the line of 08: it asks', over('20261008', give('20261008')), 10)
    rc, out = look(5, '20261007')
    check('what it said is shown', (rc, 'a person may let it through' in out), (4, True))
    check('accept on the last STATE', tool('answer41.py', last('STATE', '20261008'), 'accept', 'owner', early)[0], 0)
    check('the line of 08 again: closed', (over('20261008', give('20261008')), J(root / 'admin/HANDED_20261008.json')['closed'][:15]), (0, 'from the sealed'))
    code = over('all', give('all'))
    rc, out = look(5, 'all', '20261007', '20261008')
    check('all again: only the joint step is left; it names the two records nobody made', (code, rc, any((root / 'admin').glob('JOINT_step_*.json'))), (1, 4, True))
    opened = (here / 'opened_labels.txt').read_text('utf-8').splitlines()
    check('label files opened, each once', (len(opened), len(set(opened))), (6, 6))
print('checks=%d failed=%d' % (len(t.LOG), t.LOG.count(False)))
sys.exit(not all(t.LOG))
