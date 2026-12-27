import subprocess, threading, _winapi
from lib import *
PY = [sys.executable, '-B', '-X', 'utf8', str(HERE / 'case4.py')]


def there(x, *e):
    print('   there:', [q for q in e if os.path.lexists(L(x.base / q))])


def later(x, f):
    x.t = threading.Thread(target=f); x.t.start()


if len(sys.argv) == 1:
    print('D  a file in use; its holder lets it go during the wait, the folder is moved out and a link to a folder outside put in its place')
    x = world('D', lambda b, o: (put(b / 'one/deep/a.txt', b'made up'), put(o / 'precious/a.txt', b'precious')), ['one'])

    def hold():
        h = handle(x.base / 'one/deep/a.txt')

        def f():
            time.sleep(.7)
            close(h)
            os.rename(x.base / 'one/deep', x.r / 'elsewhere')
            _winapi.CreateJunction(str(x.out / 'precious'), str(x.base / 'one/deep'))
        later(x, f)
    at_removal(x, 'a.txt', hold)
    go(x); x.t.join()
    print('   outside/precious/a.txt there:', (x.out / 'precious/a.txt').exists(), '| the made-up one, moved:', (x.r / 'elsewhere/a.txt').exists())

    print('I3 entry one, a file, in use for 4.8 s; entry two, a folder, in use for 1.5 s when it is its turn')
    x = world('I3', lambda b, o: (put(b / 'one.dat'), put(b / 'two/c.txt'), put(b / 'two/big.bin', b'b' * 9999)), ['one.dat', 'two'])

    def hold2():
        h = handle(x.base / 'one.dat')

        def f():
            time.sleep(4)
            g = handle(x.base / 'two')
            time.sleep(.8)
            close(h)
            time.sleep(1.2)
            close(g)
        later(x, f)
    at_removal(x, 'one.dat', hold2)
    go(x); x.t.join(); there(x, 'one.dat', 'two')

    print('M  a link that is read-only')
    x = world('M', lambda b, o: (put(b / 'one/a.txt'), os.mkdir(b / 'one/aim'), _winapi.CreateJunction(str(b / 'one/aim'), str(b / 'one/link'))), ['one'])
    k32.SetFileAttributesW.argtypes = [w.LPCWSTR, w.DWORD]
    print('   set:', k32.SetFileAttributesW(L(x.base / 'one/link'), 1), hex(os.lstat(x.base / 'one/link').st_file_attributes))
    go(x); there(x, 'one', 'one/link')

    print('O  all entries go well; a folder beside them is in use for a moment at the look afterwards')
    x = world('O', lambda b, o: put(b / 'one/a.txt'), ['one'])

    def hold3():
        h = handle(x.base / 'stays')
        later(x, lambda: (time.sleep(.7), close(h)))
    at_removal(x, 'a.txt', hold3)
    go(x); x.t.join(); there(x, 'one')

    print('W  the output goes into a pipe whose reader is gone')
    q = subprocess.Popen(PY + ['pipe'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while not q.stdout.readline().startswith(b'before'):
        pass
    q.stdout.close()
    err = q.stderr.read().decode('utf-8', 'replace').strip().splitlines()
    print('   EXIT CODE', q.wait(), '| stderr', err[-1:])
    r = sorted((HERE / 'runs').glob('pipe_*'))[-1]
    print('   receipt:', (r / 'RECEIPT.jsonl').read_text('utf-8').splitlines()[-1][:300])
    print('   there:', sorted(p.name for p in (r / 'scratch').iterdir()))

    print('F  an entry of 1000 folders one below the other: what was removed when it crashed')
    q = subprocess.run(PY + ['deep'], capture_output=True)
    r = sorted((HERE / 'runs').glob('deep_*'))[-1]
    print('   EXIT CODE', q.returncode, '|', q.stderr.decode('utf-8', 'replace').strip().splitlines()[-1])
    print('   receipt, last line:', (r / 'RECEIPT.jsonl').read_text('utf-8').splitlines()[-1][-60:])
    print('   first entry (gone before):', (r / 'scratch/one').exists(), '| file at the top of the deep one:', (r / 'scratch/two/0.txt').exists(), '| the last entry:', (r / 'scratch/three').exists())
    sys.exit()

if sys.argv[1] == 'pipe':
    x = world('pipe', lambda b, o: [put(b / e / 'a.txt') for e in ('one', 'two', 'three')], ['one', 'two', 'three'])
    at_removal(x, 'one\\a.txt', lambda: time.sleep(1.5))
else:
    def fill(b, o):
        put(b / 'one/a.txt'); put(b / 'two/0.txt'); put(b / 'three/a.txt')
        p = L(b / 'two')
        for _ in range(1000):
            p += '\\d'
            os.mkdir(p)
    x = world('deep', fill, ['one', 'two', 'three'])
sys.exit(x.m.main(['delete', SHA, str(x.r / 'words.txt')]))
