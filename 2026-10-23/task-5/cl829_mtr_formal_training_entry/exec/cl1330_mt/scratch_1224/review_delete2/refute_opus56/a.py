"""Cases 1, 2, 4, 5, 6, 9, 11, 12 in one process."""
from w import *


def bg(f):
    t = threading.Thread(target=f); t.start()
    return t


print('1a new content into an existing file after the count at its turn')
x = World('1a', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/results.txt', b'old')), ['one'])
x.when('one\\a.txt', lambda: put(x.base / 'one/results.txt', b'NEW RESULT, longer than before'))
x.go(); x.there('one', 'one/results.txt')
print('1b another file under the same name after the count')
x = World('1b', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/results.txt', b'old')), ['one'])


def anew():
    os.unlink(x.base / 'one/results.txt'); put(x.base / 'one/results.txt', b'NEW FILE')


x.when('one\\a.txt', anew)
x.go(); x.there('one', 'one/results.txt')
print('1c same length, written between check() and the turn of the entry')
x = World('1c', lambda b, o: (put(b / 'one/a.txt'), put(b / 'two/results.txt', b'old')), ['one', 'two'])
x.when('one\\a.txt', lambda: put(x.base / 'two/results.txt', b'NEW'))
x.go(); x.there('two', 'two/results.txt')
print('1d control: a NEW name at the same moment')
x = World('1d', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/s/results.txt', b'old')), ['one'])
x.when('one\\a.txt', lambda: put(x.base / 'one/s/late.txt', b'NEW'))
x.go(); x.there('one', 'one/s/late.txt')


def swap(x):
    os.rename(x.base / 'one/deep', x.root / 'elsewhere')
    _winapi.CreateJunction(str(x.out / 'precious'), str(x.base / 'one/deep'))


print('2a in use at the first try, folder swapped for a junction during the wait')
fill2 = lambda b, o: (put(b / 'one/deep/a.txt', b'made up'), put(o / 'precious/a.txt', b'precious'))
x = World('2a', fill2, ['one'])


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

print('4a two names in the list, one taken away by somebody else')


def two(b, o):
    put(b / 'one/a.txt', b'q' * 9); os.link(b / 'one/a.txt', b / 'one/b.txt'); put(b / 'two/x.txt')


x = World('4a', two, ['one', 'two'])
x.when('one\\a.txt', lambda: os.unlink(x.base / 'one/a.txt'))
x.go(); x.there('one', 'one/b.txt', 'two')
print('4b one name, delete pending the old way')
x = World('4b', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/b.txt'), put(b / 'two/c.txt')), ['one', 'two'])


def pend():
    a = opened(x.base / 'one/b.txt', share=7)
    d = opened(x.base / 'one/b.txt', access=0x10000, share=7)
    c = ctypes.c_byte(1)
    assert K.SetFileInformationByHandle(d, 4, ctypes.byref(c), 1), ctypes.get_last_error()
    K.CloseHandle(d)
    print('   st_nlink', os.lstat(X(x.base / 'one/b.txt')).st_nlink)
    x.t = bg(lambda: (time.sleep(1), K.CloseHandle(a)))


x.when('one\\a.txt', pend)
x.go(); x.t.join(); x.there('one', 'one/b.txt', 'two')

print('5  a whole entry, file or folder, is taken away before its turn')
for e in ('two.dat', 'two'):
    x = World('5', lambda b, o: (put(b / 'one/a.txt'), put(b / e / 'z.txt') if e == 'two' else put(b / e), put(b / 'three/c.txt')), ['one', e, 'three'])
    x.when('one\\a.txt', lambda: os.rename(x.base / e, x.root / 'taken'))
    x.go(); x.there('one', e, 'three')

for case, seconds in (('6a one.dat in use 4.8 s, then two in use for 1.2 s more', 4.8), ('6b control: only two in use, for 2 s', 0)):
    print(case)
    x = World('6', lambda b, o: (put(b / 'one.dat'), put(b / 'two/c.txt'), put(b / 'two/d.txt')), ['one.dat', 'two'])

    def hold6():
        if seconds:
            h = opened(x.base / 'one.dat')

            def f():
                time.sleep(4); g = opened(x.base / 'two'); time.sleep(.8); K.CloseHandle(h); time.sleep(1.2); K.CloseHandle(g)
        else:
            g = opened(x.base / 'two')

            def f():
                time.sleep(2); K.CloseHandle(g)
        x.t = bg(f)
    x.when('one.dat', hold6)
    x.go(); x.t.join(); x.there('one.dat', 'two')

print('9a a folder beside the list in use for a moment at the look afterwards')
x = World('9a', lambda b, o: put(b / 'one/a.txt'), ['one'])


def hold9():
    h = opened(x.base / 'stays')
    x.t = bg(lambda: (time.sleep(.7), K.CloseHandle(h)))


x.when('one\\a.txt', hold9)
x.go(); x.t.join(); x.there('one')
print('9b a reparse point of another kind made beside the list meanwhile')
x = World('9b', lambda b, o: put(b / 'one/a.txt'), ['one'])


def other():
    p = x.base / 'stays/sock'
    put(p, b'')
    h = opened(p, access=0x40000000)
    b, n = ctypes.create_string_buffer((0x80000023).to_bytes(4, 'little') + bytes(4), 8), W.DWORD()
    K.DeviceIoControl.argtypes = [W.HANDLE, W.DWORD, W.LPVOID, W.DWORD, W.LPVOID, W.DWORD, W.LPVOID, W.LPVOID]
    print('   set', K.DeviceIoControl(h, 0x900A4, b, 8, None, 0, ctypes.byref(n), None), ctypes.get_last_error())
    K.CloseHandle(h)


x.when('one\\a.txt', other)
x.go(); x.there('one')
try:
    os.unlink(X(x.base / 'stays/sock'))
except OSError as e:
    print('   own cleaning failed', e)

print('11 a file below an entry goes away between the listing and its look, at the count at its turn')
x = World('11', lambda b, o: (put(b / 'one/a.txt'), put(b / 'two/tmp.txt'), put(b / 'two/big.bin', b'b' * 5000), put(b / 'three/c.txt')), ['one', 'two', 'three'])
real, x.on = x.m.kind, False


def kind(p):
    if x.on and x.m.short(p).endswith('two\\tmp.txt') and os.path.lexists(p):
        os.unlink(p)
    return real(p)


x.m.kind = kind
x.when('one\\a.txt', lambda: setattr(x, 'on', True))
x.go(); x.there('one', 'two', 'two/big.bin', 'three')

print('12 a junction with the read-only attribute')
x = World('12', lambda b, o: (put(b / 'one/a.txt'), os.mkdir(b / 'one/aim'), _winapi.CreateJunction(str(b / 'one/aim'), str(b / 'one/link')), K.SetFileAttributesW(X(b / 'one/link'), 1)), ['one'])
print('   attributes', hex(os.lstat(x.base / 'one/link').st_file_attributes))
x.go(); x.there('one', 'one/link', 'one/aim', 'one/a.txt')
K.SetFileAttributesW(X(x.base / 'one/link'), 0x80)
print('   after clearing it by hand: rmdir', os.rmdir(x.base / 'one/link'), x.there('one/link'))
