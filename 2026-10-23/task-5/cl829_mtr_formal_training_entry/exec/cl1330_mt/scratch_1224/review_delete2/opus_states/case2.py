import threading
from lib import *


def there(x, *e):
    print('   there:', [q for q in e if os.path.lexists(L(x.base / q))])


print('D  a file in use; its holder lets it go during the wait, the folder is moved out and a link put in its place: the next try is made without still()')
x = world('D', lambda b, o: (put(b / 'one/deep/a.txt', b'made up'), put(o / 'precious/a.txt', b'precious')), ['one'])


def hold():
    h = handle(x.base / 'one/deep/a.txt')

    def later():
        time.sleep(.7)
        close(h)
        os.rename(x.base / 'one/deep', x.r / 'elsewhere')
        _winapi.CreateJunction(str(x.out / 'precious'), str(x.base / 'one/deep'))
    x.t = threading.Thread(target=later); x.t.start()


at_removal(x, 'a.txt', hold)
go(x); x.t.join()
print('   outside/precious/a.txt there:', (x.out / 'precious/a.txt').exists(), '| the made-up one, moved:', (x.r / 'elsewhere/a.txt').exists())

print('H  a file of an entry goes away while the count at its turn runs (after the listing, before its own look)')
x = world('H', lambda b, o: (put(b / 'one/a.txt'), put(b / 'two/tmp.txt'), put(b / 'two/big.bin', b'b' * 5000), put(b / 'three/c.txt')), ['one', 'two', 'three'])
at_removal(x, 'a.txt', lambda: setattr(x, 'armed', 1))
kind, x.armed = x.m.kind, 0


def kind2(p):
    if x.armed and x.m.short(p).endswith('tmp.txt') and (x.base / 'two/tmp.txt').exists():
        os.unlink(x.base / 'two/tmp.txt')
    return kind(p)


x.m.kind = kind2
go(x); there(x, 'one', 'two', 'two/big.bin', 'three')

print('I  the tries used up on one thing are taken from the next: a file in use for 4.7 s, then a folder beside it in use for 1.2 s')
x = world('I', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/b/c.txt')), ['one'])


def hold2():
    h, g = handle(x.base / 'one/a.txt'), []

    def later():
        time.sleep(4.2)
        g.append(handle(x.base / 'one/b'))
        time.sleep(.6)
        close(h)
        time.sleep(1.4)
        close(g[0])
    x.t = threading.Thread(target=later); x.t.start()


at_removal(x, 'a.txt', hold2)
go(x); x.t.join(); there(x, 'one', 'one/a.txt', 'one/b/c.txt')
print('I2 the same folder in use as long, without the file before it')
x = world('I2', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/b/c.txt')), ['one'])


def hold3():
    g = handle(x.base / 'one/b')

    def later():
        time.sleep(2)
        close(g)
    x.t = threading.Thread(target=later); x.t.start()


at_removal(x, 'a.txt', hold3)
go(x); x.t.join(); there(x, 'one')

print('L  a file that somebody deleted the old way while another one has it open: on its way out')


def pending(p):
    """Open twice, mark for deletion the old way through one handle, close that: the name stays until the other is closed."""
    a = handle(p, share=7)
    b = handle(p, access=0x00010000, share=7)
    one = ctypes.c_byte(1)
    assert k32.SetFileInformationByHandle(b, 4, ctypes.byref(one), 1), ctypes.get_last_error()
    close(b)
    return a


x = world('L', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/b.txt'), put(b / 'two/c.txt')), ['one', 'two'])


def hold4():
    h = pending(x.base / 'one/b.txt')
    try:
        s = os.lstat(L(x.base / 'one/b.txt'))
        print('   lstat:', s.st_nlink, s.st_ino, s.st_dev)
    except OSError as e:
        print('   lstat:', e.winerror, type(e).__name__)

    def later():
        time.sleep(1.2)
        close(h)
    x.t = threading.Thread(target=later); x.t.start()


at_removal(x, 'a.txt', hold4)
go(x); x.t.join(); there(x, 'one', 'two')

print('M  a link that is read-only')
x = world('M', lambda b, o: (put(b / 'one/a.txt'), os.mkdir(b / 'one/aim'), _winapi.CreateJunction(str(b / 'one/aim'), str(b / 'one/link'))), ['one'])
k32.SetFileAttributesW.argtypes = [w.LPCWSTR, w.DWORD]
print('   set:', k32.SetFileAttributesW(L(x.base / 'one/link'), 1), hex(os.lstat(x.base / 'one/link').st_file_attributes))
go(x); there(x, 'one', 'one/link')
