"""case3.py            starts each case as a process of its own, to see the real exit code
case3.py <case>     one case; its last line is that of the script, sys.exit(main(...))"""
import subprocess
from lib import *

if len(sys.argv) == 1:
    for c, enc in (('surrogate_beside', 'utf-8'), ('surrogate_left', 'utf-8'), ('deep', 'utf-8'), ('ctrl_c_after', 'utf-8'), ('note_fails', 'utf-8'), ('gbk', 'gbk')):
        q = subprocess.run([sys.executable, '-B', str(HERE / 'case3.py'), c], capture_output=True, env=dict(os.environ, PYTHONIOENCODING=enc, PYTHONUTF8='0'))
        print('==', c, '| EXIT CODE', q.returncode)
        print('   ' + '\n   '.join(x[:230] for x in q.stdout.decode(enc, 'replace').splitlines()[2:]))
        print('   stderr, last line:', (q.stderr.decode('utf-8', 'replace').strip().splitlines() or ['-'])[-1][:230])
        r = sorted((HERE / 'runs').glob(c + '_*'))[-1]
        z = (r / 'RECEIPT.jsonl').read_text('utf-8').splitlines()
        print('   receipt:', len(z), 'lines, the last one:', z[-1][:160], '... well' + z[-1].rsplit('"well"', 1)[1] if '"well"' in z[-1] else '  NOT CLOSED')
        print('   entry there:', os.path.lexists(r / 'scratch/one'))
    sys.exit()

c = sys.argv[1]
fill = lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/b.txt'))
if c == 'deep':
    def fill(b, o):
        p = L(b / 'one')
        os.mkdir(p)
        with open(p + '\\0.txt', 'wb'):
            pass
        for _ in range(1000):
            p += '\\d'
            os.mkdir(p)
x = world(c, fill, ['one'])
if c == 'surrogate_beside':
    at_removal(x, 'b.txt', lambda: put(str(x.base) + '\\stays\\new_\udc80.txt'))
if c == 'surrogate_left':
    at_removal(x, 'b.txt', lambda: put(str(x.base) + '\\one\\late_\udc80.txt'))
    names = x.m.os.scandir
if c in ('ctrl_c_after', 'gbk'):
    st, n = x.m.state, [0]

    def state():
        n[0] += 1
        if n[0] == 2:
            if c == 'gbk':
                raise PermissionError(13, 'made up', str(x.base) + '\\stays\\caf\u00e9_\u1e9e', 5)
            raise KeyboardInterrupt
        return st()
    x.m.state = state
if c == 'note_fails':
    f, k = os.fsync, [0]

    def fsync(d):
        k[0] += 1
        if k[0] == 4:              # the closing line; one time only
            raise OSError(28, 'made up: no space')
        return f(d)
    x.m.os = NS(**{a: getattr(os, a) for a in dir(os)})
    x.m.os.fsync = fsync
sys.exit(x.m.main(['delete', SHA, str(x.r / 'words.txt')]))
