"""Tries the deletion script, the very bytes that would run, on small made-up folders on D:. Only BASE, ENTRIES, KEPT and RECEIPT are put in place of the real ones, in memory.
Usage: try_delete.py <delete_c script> <new folder on D:>"""
import contextlib
import importlib.util
import io
import json
import os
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
    m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(base), str(kept), H((kept / 'MANIFEST.tsv').read_bytes()), str(w / 'RECEIPT.jsonl')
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
say('receipt: entries before and after, words, links removed', (r[0]['before']['entries_there'], r[-1]['after']['entries_there'], r[0]['owner'], r[-1]['removed']['links'], r[-1]['well'], [e['gone'] for e in r[1:-1]]), (3, 0, '删', 2, True, [True] * 3))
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


def itself_a_link(x):
    _winapi.CreateJunction(str(x.out), str(x.base / 'w/four'))


def below_a_link(x):
    _winapi.CreateJunction(str(x.out), str(x.base / 'w/four'))
    more(lambda x: x.base / 'w/four/sub')(x)


stops('a link that leads out', link_out, 'leads out')
stops('a link that leads to a link that leads out', link_chain, 'leads out')
stops('a link that leads out to what is not there any more', link_gone, 'leads out')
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
stops('a copy on D: that is damaged', lambda x: put(x.kept / 'copy.txt', b'cope'), 'a copy on D:')
stops('another manifest', lambda x: put(x.kept / 'MANIFEST.tsv', b'sha256\n'), 'manifest')
stops('another digest than the one approved', None or (lambda x: None), 'not the one that was approved', lambda x: ('delete', '0' * 64, str(x.w / 'words.txt')))
stops('no words of the owner', lambda x: None, 'no words', lambda x: ('delete', SHA, str(x.kept / 'EMPTY')) if not put(x.kept / 'EMPTY', b' ') else ())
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

# a file in use: it stays, is named, the rest goes
x = world()
out = tree(x.out)
with open(x.base / 'w/one/a.txt', 'rb'):
    rc, said = run(x)
r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
say('a file in use stays and is named', (rc, [z.split('\\')[-1] for z in r[-1]['removed']['left']], (x.base / 'w/one/a.txt').read_bytes() == b'a' * 1000, (x.base / 'w/two').exists(), tree(x.out) == out), (2, ['a.txt: PermissionError', 'one: OSError'], True, False, True))
print('script', SHA)
print('cases wrong', bad)
sys.exit(bool(bad))
