"""Live, on made-up data: the real parent41.py with a copy of the program folder; poll_seconds 5 as in the draft release. live.py <case>"""
from common_t import *
import hashlib, threading
Q = HERE.parents[2] / 'first_read_final'
CASE = sys.argv[1]
O = out_dir('live_' + CASE)
code = O / 'code'
shutil.copytree(Q / 'code', code)
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code'), str(Q.parent / 'first_read_fields')]
import issue41
H = lambda b: hashlib.sha256(b).hexdigest()
FAULTS = {'pyc': {'seed_20261006': ['C_breaks:1']}, 'close': {'seed_20261006': ['die']}, 'refused': {'seed_20261006': ['absent']}}[CASE]
hooks = Q / 'rehearsal/hooks41.py'
release, sha = issue41.issue(O / 'issue', code, J(BASE / 'varied_ppp/parts.json'), root=str(O / 'root'), run='live', poll_seconds=5, rehearsal=dict(
    root=str(HERE.parents[1]), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults=FAULTS, generated='none', note=str(O / 'opened.txt'))))
root, T0 = O / 'root', time.time()
ENV = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME') if k in os.environ}


def say(*x):
    print('%6.1f' % (time.time() - T0), *x, flush=True)


def give(step):
    say('P', step)
    return subprocess.Popen([PY, '-B', '-s', str(code / 'parent41.py'), str(release), sha, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)


def over(p, step):
    out, err = p.communicate(timeout=100)
    say('P', step, 'rc', p.returncode, '| last line:', out.strip().splitlines()[-1][:300], err[-200:])
    return p.returncode


def tool_look(*a):
    p = subprocess.run([PY, '-B', '-s', '-X', 'utf8', str(HERE / 'w/look41.py'), str(root), *map(str, a)], capture_output=True, text=True, encoding='utf-8', env=ENV)
    keep = [x for x in p.stdout.splitlines() if 'prelabel' not in x]
    say('look41', a, '-> exit', p.returncode, *['\n          | ' + x[:330] for x in keep], p.stderr[-300:])
    return p.returncode


over(give('prelabel'), 'prelabel')
if CASE == 'pyc':
    p = give('20261006')
    while tool_look(30) != 3:
        pass
    before = sorted(x.name for x in code.iterdir())
    c = answer(root, 'HOLD_20261006_01.json', 'stage', 'session', dash_b=False)
    say('new in the program folder:', sorted({x.name for x in code.iterdir()} - set(before)))
    over(p, '20261006')
    tool_look()
    over(give('all'), 'all')
    tool_look()
    over(give('20261007'), '20261007')
    tool_look()
else:
    rc = over(give('20261006'), '20261006')
    tool_look()
    p = give('20261006')
    time.sleep(float(sys.argv[2]))
    while p.poll() is None:
        if (root / 'admin/START_20261006_02.json').exists():
            rc = tool_look(60)
            if rc:
                break
        time.sleep(.2)
    over(p, '20261006')
    tool_look()
