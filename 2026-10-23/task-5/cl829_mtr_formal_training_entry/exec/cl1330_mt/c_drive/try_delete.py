"""Tries the deletion script, the very bytes that would run, on small made-up folders on D:. Only BASE, ENTRIES, KEPT and RECEIPT are put in place of the real ones, in memory.
Usage: try_delete.py <delete_c script> <new folder on D:>"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import stat
import sys
import _winapi
from hashlib import sha256
from pathlib import Path

SCRIPT, HOME = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
assert HOME.drive.upper() == 'D:' and not HOME.exists()
HOME.mkdir()
H, bad, n = lambda b: sha256(b).hexdigest(), 0, 0
SHA = H(SCRIPT.read_bytes())
L = lambda p: '\\\\?\\' + str(Path(p))


def say(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '| observed', got, '| expected', want, flush=True)


def put(p, b=b'x'):
    os.makedirs(L(Path(p).parent), exist_ok=True)
    with open(L(p), 'wb') as f:
        f.write(b)


def tree(p):
    """Everything below a folder with its content, to see that nothing changed there."""
    r = {}
    for a, ds, fs in os.walk(L(p)):
        for x in ds + fs:
            q = os.path.join(a, x)
            r[q] = 'link' if os.path.islink(q) or os.path.isjunction(q) else 'dir' if os.path.isdir(q) else H(open(q, 'rb').read())
    return r


def world(change=lambda w: None):
    """A made-up scratch folder: three entries to go, one small one to stay, and a folder outside of it."""
    global n
    n += 1
    w = HOME / ('case_%02d' % n)
    base, out, kept = w / 'scratch', w / 'outside', w / 'kept'
    for x in (base, out, kept):
        x.mkdir(parents=True)
    put(out / 'precious.txt', b'must stay'); put(out / 'sub/more.txt', b'must stay too')
    put(base / 'stays/small.txt', b'small'); put(base / 'w/stays2.txt', b'small 2')
    put(base / 'w/one/a.txt', b'a' * 1000); put(base / 'w/one/deep/b.bin', b'b' * 5000); os.mkdir(base / 'w/one/empty')
    put(base / 'w/one/自造数据 与 空格/c d.txt', b'c'); put(base / 'w/one' / '/'.join(['long_' + 'x' * 60] * 5) / 'end.txt', b'long')      # more than 260 letters
    put(base / 'w/two/read_only.txt', b'r'); os.link(base / 'w/two/read_only.txt', base / 'w/two/second_name.txt'); os.chmod(base / 'w/two/read_only.txt', stat.S_IREAD)
    os.mkdir(base / 'w/two/ro_dir'); put(base / 'w/two/ro_dir/x.txt'); os.chmod(base / 'w/two/ro_dir', stat.S_IREAD)
    put(base / 'three.dat', b'3' * 77)
    _winapi.CreateJunction(str(base / 'stays'), str(base / 'w/one/to_stays'))        # inside of BASE, but not in the list: what it leads to must stay
    _winapi.CreateJunction(str(base / 'w/one/empty'), str(base / 'w/two/to_empty'))  # its aim is gone when it is its turn
    put(kept / 'copy.txt', b'copy')
    put(kept / 'MANIFEST.tsv', ('sha256\tbytes\tcopies\tpath\tfrom\tequal\n%s\t4\t1\tcopy.txt\tsomewhere\tyes\n' % H(b'copy')).encode())
    spec = importlib.util.spec_from_file_location('delete_%d' % n, SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.PATIENCE = 3
    m.BASE, m.KEPT, m.RECEIPT = str(base), [(str(kept), H((kept / 'MANIFEST.tsv').read_bytes()))], str(w / 'RECEIPT.jsonl')
    x = NS(m=m, w=w, base=base, out=out, kept=kept, paths=[str(base / 'w/one'), str(base / 'w/two'), str(base / 'three.dat')])
    m.ENTRIES = [(p, *m.look(p)[:4]) for p in x.paths]
    change(x)
    (w / 'words.txt').write_text('删', 'utf-8')
    return x


class NS:
    def __init__(self, **k):
        self.__dict__.update(k)


def run(x, *argv):
    o = io.StringIO()
    with contextlib.redirect_stdout(o):
        rc = x.m.main(list(argv) or ['delete', SHA, str(x.w / 'words.txt')])
    return rc, o.getvalue().strip().split('\n')


# all well
x = world()
out, stays = tree(x.out), {k: v for k, v in tree(x.base).items() if not any(x.m.same(k) == x.m.same(p) or x.m.inside(k, p) for p in x.paths)}
all_ = tree(x.base)
rc, said = run(x, 'check')
say('check: finds all, removes nothing', (rc, tree(x.base) == all_, (x.w / 'RECEIPT.jsonl').exists()), (0, True, False))
rc, said = run(x)
print('     ', *said, sep='\n      ')
say('the three entries are gone, the rest of the folder is as it was', (rc, [os.path.lexists(p) for p in x.paths], tree(x.base) == stays), (0, [False] * 3, True))
say('what a link led to, inside but not in the list, is there', (x.base / 'stays/small.txt').read_bytes(), b'small')
say('the folder outside is as it was', tree(x.out) == out, True)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('receipt: entries before and after, words, links removed', (r[0]['before']['entries_there'], r[-1]['after']['entries_there'], r[0]['owner'], r[-1]['removed']['links'], r[-1]['well'], [e['gone'] for e in r if 'entry' in e]), (3, 0, '删', 2, True, [True] * 3))
say('receipt: free space before and after are there', all(type(z['free_on_the_drive']) is int for z in (r[0]['before'], r[-1]['after'])), True)
rc, said = run(x)
say('a second time: refused', (rc, 'run before' in said[-1]), (1, True))


def stops(name, change, word, argv=None):
    """The whole run stops, nothing at all is removed, inside and outside."""
    x = world(change)
    a, b = tree(x.base), tree(x.out)
    rc, said = run(x, *(argv(x) if argv else ()))
    say(name + ': stops, nothing removed', (rc, word in said[-1], tree(x.base) == a, tree(x.out) == b, (x.w / 'RECEIPT.jsonl').exists()), (1, True, True, True, False))
    if word not in said[-1]:
        print('      said', said[-1])


def more(*p):
    return lambda x: x.m.ENTRIES.extend((str(q(x)), 1, 0, 0, 1) for q in p)


def again(x):                                            # counted anew, so that only the link itself can stop the run
    look, x.m.leads = x.m.leads, lambda p: (str(x.base / 'stays'),) * 2
    x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
    x.m.leads = look


def link_out(x):
    _winapi.CreateJunction(str(x.out), str(x.base / 'w/one/deep/leads_out'))
    again(x)


def link_chain(x):
    _winapi.CreateJunction(str(x.out), str(x.base / 'stays/leads_out'))
    _winapi.CreateJunction(str(x.base / 'stays/leads_out'), str(x.base / 'w/one/deep/first_inside'))
    again(x)


def link_gone(x):
    _winapi.CreateJunction(str(x.out / 'sub'), str(x.base / 'w/one/deep/leads_out_and_gone'))
    os.rename(x.out / 'sub', x.out / 'sub_renamed')
    again(x)


def link_chain_gone(x):
    link_chain(x)
    os.rename(x.out / 'sub', x.out / 'sub_renamed')
    _winapi.CreateJunction(str(x.out / 'sub_renamed'), str(x.base / 'w/one/deep/second'))
    os.rmdir(x.base / 'w/one/deep/second')
    _winapi.CreateJunction(str(x.base / 'stays/leads_out/sub_renamed'), str(x.base / 'w/one/deep/through'))
    os.rmdir(x.base / 'w/one/deep/first_inside')
    os.rename(x.out / 'sub_renamed', x.out / 'sub')          # what is left: a link to BASE/stays/leads_out/sub_renamed, whose end is not there
    again(x)


def link_out_and_in(x):
    _winapi.CreateJunction(str(x.base / 'stays'), str(x.out / 'back'))
    _winapi.CreateJunction(str(x.out / 'back'), str(x.base / 'w/one/deep/out_and_in'))
    again(x)


def link_ring(x):
    for a, b in (('ring_a', 'ring_b'), ('ring_b', 'ring_a')):
        os.makedirs(x.base / 'w/one/deep' / b, exist_ok=True)
        _winapi.CreateJunction(str(x.base / 'w/one/deep' / b), str(x.base / 'w/one/deep' / (a + '_')))
    for a in ('ring_a', 'ring_b'):
        os.rmdir(x.base / 'w/one/deep' / a)
        os.rename(x.base / 'w/one/deep' / (a + '_'), x.base / 'w/one/deep' / a)
    again(x)


def itself_a_link(x):
    _winapi.CreateJunction(str(x.out), str(x.base / 'w/four'))


def below_a_link(x):
    _winapi.CreateJunction(str(x.out), str(x.base / 'w/four'))
    more(lambda x: x.base / 'w/four/sub')(x)


stops('a link that leads out', link_out, 'leads out')
stops('a link that leads to a link that leads out', link_chain, 'leads out')
stops('a link that leads out to what is not there any more', link_gone, 'leads out')
stops('a link that leads through a link to the outside, where its end is gone', link_chain_gone, 'leads out')
stops('a link that leads out and back in again', link_out_and_in, 'leads out')
stops('two links that lead to each other', link_ring, 'without an end')
stops('an entry that is a link to the outside', lambda x: (itself_a_link(x), more(lambda x: x.base / 'w/four')(x)), 'a link in the path')
stops('an entry below a link to the outside', below_a_link, 'a link in the path')
stops('a path outside', more(lambda x: x.out), 'not inside BASE')
stops('a path outside by ..', more(lambda x: str(x.base) + '\\..\\outside'), 'normal form')
stops('a neighbour whose name begins like BASE', lambda x: (put(str(x.base) + '_2/a.txt'), more(lambda x: str(x.base) + '_2')(x)), 'not inside BASE')
stops('BASE itself, as the only entry', lambda x: setattr(x.m, 'ENTRIES', [(str(x.base), *x.m.look(str(x.base))[:4])]), 'not inside BASE')
stops('BASE itself, beside the others', more(lambda x: x.base), 'inside another entry')
stops('a pattern', more(lambda x: str(x.base) + '\\w\\*'), 'plain absolute')
stops('forward slashes', more(lambda x: str(x.base).replace('\\', '/') + '/stays'), 'plain absolute')
stops('a point at the end of a name, which Windows drops', more(lambda x: str(x.base / 'stays') + '.'), 'normal form')
stops('an entry that is not there', more(lambda x: x.base / 'w/nothing'), 'not there')
stops('an entry inside another one', more(lambda x: x.base / 'w/one/deep'), 'inside another entry')
stops('an entry twice, in other letters', more(lambda x: str(x.base / 'W/ONE')), 'twice')
stops('a file more than counted', lambda x: put(x.base / 'w/one/new.txt'), 'changed since')
stops('a file longer than counted', lambda x: put(x.base / 'w/one/a.txt', b'a' * 1001), 'changed since')
stops('a file with a second name outside', lambda x: os.link(x.base / 'w/one/a.txt', x.out / 'second.txt'), 'second name outside')
stops('an entry that is one file with a second name outside', lambda x: os.link(x.base / 'three.dat', x.out / 'three.dat'), 'second name outside')
stops('a copy on D: that is damaged', lambda x: put(x.kept / 'copy.txt', b'cope'), 'a copy on D:')
stops('another manifest', lambda x: put(x.kept / 'MANIFEST.tsv', b'sha256\n'), 'manifest')
stops('another digest than the one approved', None or (lambda x: None), 'not the one that was approved', lambda x: ('delete', '0' * 64, str(x.w / 'words.txt')))
stops('no words of the owner', lambda x: None, 'another one', lambda x: ('delete', SHA, str(x.kept / 'EMPTY')) if not put(x.kept / 'EMPTY', b' ') else ())
stops('words of the owner that say no', lambda x: None, 'another one', lambda x: ('delete', SHA, str(x.kept / 'NO')) if not put(x.kept / 'NO', '先不删。'.encode()) else ())
stops('only a byte order mark', lambda x: None, 'another one', lambda x: ('delete', SHA, str(x.kept / 'MARK')) if not put(x.kept / 'MARK', b'\xef\xbb\xbf\r\n') else ())
stops('without the word delete', lambda x: None, 'usage', lambda x: (SHA,))

# a link to the outside that comes only after the look: the removal looks once more, stops there, and does not go through it
x = world()
out, look = tree(x.out), x.m.check


def later():
    r = look()
    _winapi.CreateJunction(str(x.out), str(x.base / 'w/two/ro_dir/late'))
    return r


x.m.check = later
rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a link to the outside made after the look: stopped at it, the outside is as it was', (rc, 'leads out' in r[-1]['removed']['stopped'], tree(x.out) == out, (x.base / 'three.dat').exists(), r[-1]['well']), (2, True, True, True, False))

# somebody works in the folder while it goes: a folder is moved away and a link put in its place, and a file gets a second name outside
def during(x, at, do):
    """do() at the moment the removal, not the look before it, comes to this path."""
    f, g, x.did, x.deep = x.m.kind, x.m.remove, False, 0

    def kind(p):
        r = f(p)
        if x.deep and x.m.short(p).endswith(at) and not x.did:
            x.did = True
            do()
        return r

    def remove(*a):
        x.deep += 1
        try:
            return g(*a)
        finally:
            x.deep -= 1
    x.m.kind, x.m.remove = kind, remove


def swap(x):
    os.rename(x.base / 'w/one', x.out / 'one_moved')
    _winapi.CreateJunction(str(x.out / 'one_moved'), str(x.base / 'w/one'))


x = world()
during(x, 'w\\one\\deep\\b.bin', lambda: swap(x))
rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a folder moved out while it goes, a link in its place: stopped, what was moved out is there', (rc, x.did, 'leads to another place' in r[-1]['removed']['stopped'], (x.out / 'one_moved/deep/b.bin').exists(), (x.out / 'precious.txt').exists(), (x.base / 'three.dat').exists()), (2, True, True, True, True, True))
x = world()
during(x, 'w\\two', lambda: os.link(x.base / 'w/two/read_only.txt', x.out / 'third_name.txt'))
rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a read-only file gets a name outside while the rest goes: stopped, it is still read-only', (rc, x.did, 'got another name' in r[-1]['removed']['stopped'], bool(os.stat(x.out / 'third_name.txt').st_file_attributes & stat.FILE_ATTRIBUTE_READONLY)), (2, True, True, True))

# a link that cannot be removed: it stays and is named, the rest goes
x = world()
out, real = tree(x.out), os.rmdir


def refuse(p, *a, **k):
    if str(p).endswith('to_stays'):
        raise PermissionError(13, 'made up', str(p), 5)
    return real(p, *a, **k)


os.rmdir = refuse
rc, said = run(x)
os.rmdir = real
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a link that cannot be removed stays and is named, the rest goes', (rc, [z.split('\\')[-1] for z in r[-1]['removed']['left']], (x.base / 'w/two').exists(), (x.base / 'three.dat').exists(), tree(x.out) == out, r[-1]['removed']['stopped']), (2, ['to_stays: PermissionError'], False, False, True, None))

# a file in use: it stays, is named, the rest goes
x = world()
out = tree(x.out)
with open(x.base / 'w/one/a.txt', 'rb'):
    rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a file in use stays and is named', (rc, [z.split('\\')[-1] for z in r[-1]['removed']['left']], (x.base / 'w/one/a.txt').read_bytes() == b'a' * 1000, (x.base / 'w/two').exists(), tree(x.out) == out), (2, ['a.txt: PermissionError'], True, False, True))


def receipt(x):
    return [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]


def after_look(x, do):
    look = x.m.check

    def check():
        r = look()
        do()
        return r
    x.m.check = check


import subprocess
import threading
import time
HOLD = HOME / 'hold.py'
HOLD.write_text('''import ctypes, sys, time
from ctypes import wintypes as w
f = ctypes.WinDLL('kernel32', use_last_error=True).CreateFileW
f.restype, f.argtypes = w.HANDLE, [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
h = f(sys.argv[1], 0x80000000, 0, None, 3, 0x02000000, None)      # shares nothing
print('held' if h != w.HANDLE(-1).value else 'NOT HELD', flush=True)
time.sleep(float(sys.argv[2]))
''', 'utf-8')


def held(p, seconds):
    q = subprocess.Popen([sys.executable, '-B', str(HOLD), str(p), str(seconds)], stdout=subprocess.PIPE, text=True)
    assert q.stdout.readline().strip() == 'held'
    return q


for what, at in (('a file', 'w/one/deep/b.bin'), ('a folder', 'w/one/deep')):
    x = world()
    after_look(x, lambda: held(x.base / at, 1.5))
    rc, said = run(x)
    say(what + ' that is in use for a moment after the look goes a little later', (rc, os.path.lexists(x.base / 'w/one'), receipt(x)[-1]['removed']['waited'] > 0), (0, False, True))
x = world()
q = held(x.base / 'w/one/deep', 8)
a = tree(x.out)
rc, said = run(x)
say('a folder in use before the look: stops, nothing removed', (rc, 'STOPPED' in said[-1], (x.base / 'w/two').exists(), (x.w / 'RECEIPT.jsonl').exists()), (1, True, True, False))
q.wait()
x = world()
after_look(x, lambda: put(x.base / 'w/two/new_result.txt', b'new'))
rc, said = run(x)
r = receipt(x)[-1]
say('something written into an entry after the look: this entry stays whole and is named, the others go', (rc, (x.base / 'w/two/new_result.txt').read_bytes(), (x.base / 'w/two/read_only.txt').exists(), (x.base / 'w/one').exists(), (x.base / 'three.dat').exists(), 'not begun' in r['removed']['left'][0], len(r['removed']['left'])),
    (2, b'new', True, False, False, True, 1))
x = world()
during(x, 'deep\\b.bin', lambda: put(x.base / 'w/one/自造数据 与 空格/late.txt', b'late'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('something written into an entry while it goes: it stays and is named, everything else goes', (rc, x.did, [z.split('\\')[-1] for z in r['left']], (x.base / 'w/one/自造数据 与 空格/late.txt').read_bytes(), (x.base / 'w/one/自造数据 与 空格/c d.txt').exists(), (x.base / 'w/two').exists()),
    (2, True, ['late.txt: written after the count'], b'late', False, False))
x = world()
during(x, 'c d.txt', lambda: os.unlink(x.base / 'w/one/自造数据 与 空格/c d.txt'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a file that somebody else takes away in the middle is named, everything else goes', (rc, x.did, [z.split('\\')[-1] for z in r['vanished']], r['left'], [os.path.lexists(p) for p in x.paths]), (2, True, ['c d.txt'], [], [False] * 3))
x = world()
during(x, 'w\\two', lambda: (put(x.base / 'w/log.txt', b'log'), put(x.base / 'w/stays2.txt', b'changed')))
rc, said = run(x)
r = receipt(x)[-1]
say('others write beside the entries meanwhile: well, and named', (rc, r['well'], [z.split('\\')[-1] for z in r['not_in_the_list_new_or_changed']], r['not_in_the_list_and_gone']), (0, True, ['log.txt', 'stays2.txt'], []))
x = world()
during(x, 'w\\two', lambda: os.unlink(x.base / 'w/stays2.txt'))
rc, said = run(x)
r = receipt(x)[-1]
say('something beside the entries is gone afterwards: not well, and named', (rc, r['well'], [z.split('\\')[-1] for z in r['not_in_the_list_and_gone']]), (2, False, ['stays2.txt']))
def failing(x, times, error=OSError(13, 'made up')):
    n_state, st = [0], x.m.state

    def state():
        n_state[0] += 1
        if 1 < n_state[0] <= 1 + times:
            raise error
        return st()
    x.m.state = state


for times, error, want in ((2, OSError(13, 'made up'), (0, True, True, True, 9 - 1)), (9, OSError(13, 'made up'), (2, False, False, True, 8)), (9, KeyboardInterrupt(), (2, False, False, True, 8))):
    x = world()
    failing(x, times, error)
    rc, said = run(x)
    r = receipt(x)[-1]
    say('the look afterwards fails %d times, %s' % (times, type(error).__name__), (rc, bool(r['after']), r['well'], type((r['after'] or r)['free_on_the_drive']) is int, r['removed']['files']), want)
x = world()
during(x, 'three.dat', lambda: held(x.base / 'stays', 1.5))
rc, said = run(x)
say('a folder beside the list is in use for a moment at the look afterwards', (rc, receipt(x)[-1]['after']['entries_there']), (0, 0))

# the states of the second review
x = world()
during(x, 'deep\\b.bin', lambda: put(x.base / 'w/one/自造数据 与 空格/c d.txt', b'a new result'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('new content in an old file after the count: it stays and is named', (rc, x.did, [z.split('\\')[-1] for z in r['left']], (x.base / 'w/one/自造数据 与 空格/c d.txt').read_bytes(), (x.base / 'w/two').exists()), (2, True, ['c d.txt: written after the count'], b'a new result', False))
x = world()
after_look(x, lambda: put(x.base / 'w/one/a.txt', b'A' * 1000))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('an old file written anew with the same length between the two looks: the entry stays whole', (rc, (x.base / 'w/one/a.txt').read_bytes() == b'A' * 1000, (x.base / 'w/one/deep/b.bin').exists(), 'another name, size or time' in r['left'][0], (x.base / 'w/two').exists()), (2, True, True, True, False))
x = world()
put(x.out / 'fake/b.bin', b'must stay')


def let_go_and_swap():
    q = held(x.base / 'w/one/deep/b.bin', 1.2)

    def later():
        q.wait()
        time.sleep(.05)
        for _ in range(200):
            try:
                os.rename(x.base / 'w/one/deep', x.out / 'moved')
                break
            except OSError:
                time.sleep(.002)
        _winapi.CreateJunction(str(x.out / 'fake'), str(x.base / 'w/one/deep'))
    threading.Thread(target=later).start()


during(x, 'deep\\b.bin', let_go_and_swap)
rc, said = run(x)
time.sleep(.5)
r = receipt(x)[-1]['removed']
say('a folder swapped for a link to the outside while a file in it is waited for: nothing outside goes', ((x.out / 'fake/b.bin').read_bytes(), rc), (b'must stay', 2))
x = world()
for k in range(1, 1401):
    os.mkdir(L(x.base / 'w/two') + '\\d' * k)
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
rc, said = run(x)
r = receipt(x)[-1]
say('folders 1,400 deep: whatever comes, the receipt has its end, and it is not called nothing removed', (rc in (0, 2), 'well' in r, (r['removed']['stopped'] or 'none')[:14], (x.base / 'w/one').exists()), (True, True, 'RecursionError', False))
x = world()
during(x, 'w\\two', lambda: put(str(x.base / 'w') + '\\half_\ud83d.txt', b'x'))
rc, said = run(x)
say('a name beside the list that is no proper text', (rc, receipt(x)[-1]['well'], len(receipt(x)[-1]['not_in_the_list_new_or_changed'])), (0, True, 1))
x = world()
os.link(x.base / 'w/one/a.txt', x.base / 'w/one/z_second.txt')
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
during(x, 'one\\a.txt', lambda: os.unlink(x.base / 'w/one/a.txt'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('one of two names is taken away by somebody: named, the rest goes', (rc, x.did, r['stopped'], [z.split('\\')[-1] for z in r['vanished']], [os.path.lexists(p) for p in x.paths]), (2, True, None, ['a.txt'], [False] * 3))
x = world()
os.link(x.base / 'w/one/a.txt', x.base / 'w/one/z_second.txt')
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
during(x, 'one\\a.txt', lambda: os.link(x.base / 'w/one/a.txt', x.out / 'third.txt'))
rc, said = run(x)
say('a file gets one name more while the entry goes: it stops', (rc, 'another name' in receipt(x)[-1]['removed']['stopped'], (x.out / 'third.txt').exists()), (2, True, True))
x = world()
during(x, 'c d.txt', lambda: (os.chmod(x.base / 'w/two/read_only.txt', stat.S_IWRITE), [os.unlink(x.base / 'w/two' / z) for z in ('read_only.txt', 'second_name.txt')], os.rmdir(x.base / 'w/two/to_empty'), os.unlink(x.base / 'w/two/ro_dir/x.txt'), os.chmod(x.base / 'w/two/ro_dir', stat.S_IWRITE), os.rmdir(x.base / 'w/two/ro_dir'), os.rmdir(x.base / 'w/two')))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a whole entry is taken away before its turn: named, the next one goes', (rc, r['stopped'], [z.split('\\')[-1] for z in r['vanished']], (x.base / 'three.dat').exists()), (2, None, ['two'], False))
# the states of the third review
x = world()
during(x, 'three.dat', lambda: shutil.move(x.base, x.w / 'moved_away'))
rc, said = run(x)
r = receipt(x)[-1]
say('the whole scratch folder is gone before the look afterwards: the receipt has its end, not called nothing removed', (rc, r['well'], r['after']['entries_there'], len(r['not_in_the_list_and_gone']) > 0, (x.w / 'moved_away/stays/small.txt').exists()), (2, False, 0, True, True))
x = world()
x.m.shutil = type('s', (), dict(vars(shutil), disk_usage=staticmethod(lambda p, n=[0]: n.__setitem__(0, n[0] + 1) or (shutil.disk_usage(p) if n[0] == 1 else 1 / 0))))
rc, said = run(x)
say('the free space cannot be asked afterwards: the receipt has its end', (rc, receipt(x)[-1]['well'], receipt(x)[-1]['after'], 'ZeroDivisionError' in receipt(x)[-1]['why']), (2, False, None, True))
x = world()
os.mkdir(x.base / 'w/one/z')
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
during(x, 'one\\a.txt', lambda: _winapi.CreateJunction(str(x.out), str(x.base / 'w/one/z/leads_out')))
out = tree(x.out)
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a link to the outside made while its entry goes: the rest stops', (rc, x.did, 'leads out' in r['stopped'], tree(x.out) == out, (x.base / 'w/two/read_only.txt').exists(), (x.base / 'three.dat').exists()), (2, True, True, True, True, True))
x = world()
during(x, 'deep\\b.bin', lambda: (shutil.move(x.base / 'w/one/自造数据 与 空格', x.out / 'moved'), _winapi.CreateJunction(str(x.out / 'moved'), str(x.base / 'w/one/自造数据 与 空格'))))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a folder whose turn comes later is moved out, a link in its place: the rest stops', (rc, x.did, 'leads out' in r['stopped'], (x.out / 'moved/c d.txt').exists(), (x.base / 'three.dat').exists()), (2, True, True, True, True))
x = world()
during(x, 'ro_dir\\x.txt', lambda: put(x.base / 'w/two/ro_dir/late.txt', b'late'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a new file in a folder that was listed already: it stays and is named', (rc, x.did, (x.base / 'w/two/ro_dir/late.txt').read_bytes(), [z.split('\\')[-1] for z in r['left']], (x.base / 'three.dat').exists()), (2, True, b'late', ['ro_dir: OSError, in it: late.txt'], False))
x = world()
after_look(x, lambda: os.rename(x.base / 'w/one/a.txt', x.base / 'w/one/renamed.txt'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a file renamed between the two looks: the entry stays whole', (rc, (x.base / 'w/one/renamed.txt').exists(), (x.base / 'w/one/deep/b.bin').exists(), 'another name, size or time' in r['left'][0]), (2, True, True, True))
stops('a link that stays leads into the list', lambda x: _winapi.CreateJunction(str(x.base / 'w/one/deep'), str(x.base / 'stays/into_one')), 'leads into the list')
stops('a link that stays leads to an entry itself', lambda x: _winapi.CreateJunction(str(x.base / 'w/two'), str(x.base / 'stays/to_two')), 'leads into the list')
x = world()
real = os.fsync
n_sync = [0]


def fsync(fd):
    n_sync[0] += 1
    if n_sync[0] == 8:                                   # head, two for each of the three entries, then the end
        raise OSError(28, 'made up')
    return real(fd)


x.m.os = type('o', (), dict(vars(os), fsync=staticmethod(fsync)))
rc, said = run(x)
say('the last line of the receipt fails: not called well', (rc, 'could not be closed' in ' '.join(said), 'NOT ALL WELL' in said[-1]), (2, True, True))


class Gone(io.StringIO):
    def write(self, s):
        raise OSError(22, 'made up')


x = world()
with contextlib.redirect_stdout(Gone()):
    rc = x.m.main(['delete', SHA, str(x.w / 'words.txt')])
say('nobody reads the output any more: the run goes on to its end', (rc, receipt(x)[-1]['well'], [os.path.lexists(p) for p in x.paths]), (0, True, [False] * 3))
q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(SCRIPT)], capture_output=True, text=True, encoding='utf-8')
say('the file itself, started without anything: exit 1', (q.returncode, q.stdout.strip(), q.stderr), (1, 'STOPPED, nothing removed: Stop: usage', ''))
x = world()
rc, said = run(x, 'delete', SHA.upper(), str(x.w / 'words.txt'))
say('the digest in capitals', rc, 0)
x = world()
(x.w / 'words.txt').write_bytes(b'\xef\xbb\xbf' + '删'.encode() + b'\r\n')
rc, said = run(x)
say('the word with a byte order mark and a line end, as PowerShell writes it', rc, 0)

x = world()                                              # Ctrl+C in the second entry
def stop_here():
    raise KeyboardInterrupt
during(x, 'w\\two\\read_only.txt', stop_here)
rc, said = run(x)
r = receipt(x)
say('Ctrl+C in the second entry: the receipt is closed and names it', (rc, r[-1]['removed']['stopped'][:17], [z['begins'].split('\\')[-1] for z in r if 'begins' in z], [z['gone'] for z in r if 'entry' in z], r[-1]['after']['entries_there'], (x.base / 'three.dat').exists()), (2, 'KeyboardInterrupt', ['one', 'two'], [True], 2, True))
rc, said = run(x)
say('and a second call is refused', (rc, 'run before' in said[-1], (x.base / 'three.dat').exists()), (1, True, True))
print('script', SHA)
print('cases wrong', bad)
sys.exit(bool(bad))
