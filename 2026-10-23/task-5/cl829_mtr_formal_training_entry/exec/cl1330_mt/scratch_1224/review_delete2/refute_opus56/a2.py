"""Cases 2 and 12 once more: my own helper did not hand on the names with an underscore."""
import _winapi
from w import *


def bg(f):
    t = threading.Thread(target=f); t.start()
    return t


def swap(x):
    os.rename(x.base / 'one/deep', x.root / 'elsewhere')
    _winapi.CreateJunction(str(x.out / 'precious'), str(x.base / 'one/deep'))


def fill2(b, o):
    put(b / 'one/deep/a.txt', b'made up'); put(o / 'precious/a.txt', b'precious')


for ro in (False, True):
    print('2a in use at the first try, folder swapped for a junction during the wait; read-only:', ro)
    x = World('2a', fill2, ['one'])
    if ro:
        os.chmod(x.base / 'one/deep/a.txt', stat.S_IREAD); os.chmod(x.out / 'precious/a.txt', stat.S_IREAD)

    def hold():
        h = opened(x.base / 'one/deep/a.txt')
        x.t = bg(lambda: (time.sleep(1.2), K.CloseHandle(h), swap(x)))
    x.when('deep\\a.txt', hold)
    x.go(); x.t.join()
    print('   outside/precious/a.txt there:', (x.out / 'precious/a.txt').exists(), '| moved one there:', (x.root / 'elsewhere/a.txt').exists())
print('2b control: the same swap before the first try')
x = World('2b', fill2, ['one'])
x.when('deep\\a.txt', lambda: swap(x))
x.go()
print('   outside/precious/a.txt there:', (x.out / 'precious/a.txt').exists())

for ro in (False, True):
    print('12 a junction; with the read-only attribute:', ro)

    def fill(b, o):
        put(b / 'one/a.txt'); os.mkdir(b / 'one/aim'); _winapi.CreateJunction(str(b / 'one/aim'), str(b / 'one/link'))
        if ro:
            assert K.SetFileAttributesW(X(b / 'one/link'), 1)
    x = World('12', fill, ['one'])
    print('   attributes', hex(os.lstat(x.base / 'one/link').st_file_attributes))
    x.go(); x.there('one', 'one/link', 'one/aim', 'one/a.txt')
