"""b.py starts each case as a process of its own; b.py <case> is one case and ends as the script does."""
import subprocess
from w import *


def deep(p, n):
    p = X(p); os.mkdir(p)
    for _ in range(n):
        p += '\\d'; os.mkdir(p)


def undeep(p):
    p, c = X(p), []
    while os.path.isdir(p + '\\d'):
        p += '\\d'; c.append(p)
    for q in reversed(c):
        os.rmdir(q)
    return len(c)


if len(sys.argv) == 1:
    env = {k: v for k, v in os.environ.items() if k not in ('PYTHONUTF8', 'PYTHONIOENCODING')}
    for c in ('deep', 'surrogate', 'gbk', 'note', 'print', 'ctrl_c', 'pipe'):
        o = HERE / 'runs' / ('out_' + c + '.txt')
        o.parent.mkdir(exist_ok=True)
        cmd = [sys.executable, '-B', *(() if c == 'gbk' else ('-X', 'utf8')), str(HERE / 'b.py'), c]
        if c == 'pipe':
            q = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
            while not q.stdout.readline().startswith(b'before'):
                pass
            q.stdout.close(); err = q.stderr.read(); rc = q.wait(); said = b''
        else:
            with open(o, 'wb') as f:
                q = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, env=env)
            rc, err, said = q.returncode, q.stderr, o.read_bytes()
        print('==', c, '| EXIT CODE', rc)
        for z in said.decode('gbk' if c == 'gbk' else 'utf-8', 'replace').splitlines()[2:]:
            print('   said:', z[:260])
        print('   stderr:', (err.decode('utf-8', 'replace').strip().splitlines() or ['-'])[-1][:200])
        r = sorted((HERE / 'runs').glob(c + '_*'))[-1]
        z = (r / 'RECEIPT.jsonl').read_text('utf-8').splitlines()
        for y in z[1:]:
            print('   receipt:', y[:420])
        print('   closing lines:', sum('"removed"' in y for y in z), '| below BASE:', sorted(p.name for p in (r / 'scratch').iterdir()))
        if c == 'deep':
            print('   0.txt of the deep entry there:', (r / 'scratch/two/0.txt').exists(), '| own cleaning, levels', undeep(r / 'scratch/two'))
    sys.exit()

c = sys.argv[1]
if c == 'deep':
    x = World(c, lambda b, o: (put(b / 'one/a.txt'), deep(b / 'two', 1100), put(b / 'two/0.txt'), put(b / 'three/a.txt')), ['one', 'two', 'three'])
else:
    x = World(c, lambda b, o: [put(b / e / 'a.txt') for e in ('one', 'two', 'three')], ['one', 'two', 'three'])
if c == 'surrogate':
    x.when('three\\a.txt', lambda: put(str(x.base) + '\\stays\\new_\udc80.txt'))
if c == 'gbk':
    put(x.base / 'stays/caf\u1e9e/z.txt')

    def hold():
        x.h = opened(x.base / 'stays/caf\u1e9e')
    x.when('three\\a.txt', hold)
if c == 'note':
    x.m.os = type(os)('os2'); x.m.os.__dict__.update(os.__dict__)

    def fsync(d, n=[0]):
        n[0] += 1
        if n[0] == 8:                      # 1 + 2 * 3 lines before; the closing line, once
            raise OSError(28, 'made up: no space')
        return os.fsync(d)
    x.m.os.fsync = fsync
if c == 'print':
    out = sys.stdout

    class Once:
        done = False

        def write(self, s):
            if s.startswith('after') and not self.done:
                self.done = True
                raise OSError(28, 'made up')
            return out.write(s)

        def flush(self):
            out.flush()
    sys.stdout = Once()
if c == 'ctrl_c':
    rest, n = x.m.rest, [0]

    def rest2():
        n[0] += 1
        if n[0] == 2:
            _thread.interrupt_main()       # a real SIGINT, arrives while the real look runs
        return rest()
    x.m.rest = rest2
if c == 'pipe':
    x.when('one\\a.txt', lambda: time.sleep(1.5))
sys.exit(x.m.main(x.args()))
