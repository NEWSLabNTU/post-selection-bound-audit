"""Dry tests of delete_copy.py. NOTHING IS DELETED: inside the imported module os.unlink, os.rmdir and os.chmod are
replaced by recorders that only write down the path they were called with and where that path resolves to.
Made-up folders and links, all below this folder on D:, every link leads to a folder made here."""
import importlib.util
import os
import stat
import subprocess
import sys
import types
from hashlib import sha256
from pathlib import Path
import _winapi

HERE = Path(__file__).resolve().parent
assert HERE.name == 'reach_outside' and HERE.drive.upper() == 'D:'
SCRIPT = HERE.parent / 'delete_copy.py'
assert sha256(SCRIPT.read_bytes()).hexdigest() == 'ca1182a82a8ba5e86e185aaa8b65186bbea3876d9ba25a0aff5ab71d367194a3'
HOME = HERE / sys.argv[1]
HOME.mkdir()                                            # must be new
L = lambda p: '\\\\?\\' + str(p)
J = lambda aim, p: _winapi.CreateJunction(str(aim), str(p))
own = lambda s: str(s).replace(str(HERE), '<own>')


class Recorder(types.ModuleType):
    """The os module as the script sees it, without any call that removes or changes something."""
    def __init__(self, calls):
        super().__init__('os_recorder')
        self.__dict__.update({k: getattr(os, k) for k in ('lstat', 'path', 'readlink', 'scandir', 'fsync')})
        for name in ('unlink', 'rmdir', 'chmod'):
            self.__dict__[name] = lambda p, *a, _n=name: calls.append((_n, p[4:], os.path.realpath(os.path.dirname(p)) + '\\' + os.path.basename(p)))


def put(p, b=b'x'):
    os.makedirs(L(Path(p).parent), exist_ok=True)
    with open(L(p), 'xb') as f:
        f.write(b)


class World:
    def __init__(self, name):
        w = HOME / name
        self.base, self.out = w / 'scratch', w / 'outside'
        put(self.out / 'precious.txt', b'must stay'); put(self.out / 'sub/more.txt', b'must stay too')
        put(self.base / 'stays/small.txt'); put(self.base / 'w/one/a.txt'); put(self.base / 'w/one/deep/b.bin'); put(self.base / 'w/two/c.txt')
        spec = importlib.util.spec_from_file_location('m_' + name, SCRIPT)
        self.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.m)
        self.calls = []
        self.m.os = Recorder(self.calls)
        self.m.BASE = str(self.base)
        self.m.kept = lambda: 0                         # the copies on D: are not the question here
        self.paths = [str(self.base / 'w/one'), str(self.base / 'w/two')]

    def count(self):
        """The list as it would have been written for this state; own counting, no judgement on links."""
        self.m.ENTRIES = []
        for p in self.paths:
            f = d = l = z = 0
            todo = [L(p)] if os.path.isdir(p) else []
            if not todo:
                f, z = 1, os.lstat(L(p)).st_size
            while todo:
                for e in os.scandir(todo.pop()):
                    s = os.lstat(e.path)
                    if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT: l += 1
                    elif stat.S_ISDIR(s.st_mode): d += 1; todo.append(e.path)
                    else: f += 1; z += s.st_size
            self.m.ENTRIES.append((p, f, d, l, z))

    def check(self):
        try:
            return 'PASSES', self.m.check()
        except (self.m.Stop, OSError, ValueError) as e:
            return 'STOPS', own(e)

    def outside(self):
        """Recorded calls whose place is not inside BASE."""
        return [c for c in self.calls if not self.m.inside(c[2], self.base.__str__())]


# ---------- 1  links in an entry, checked only ----------
def sym(aim, p, d=False):
    os.symlink(str(aim), L(p), target_is_directory=d)


def mklink_volume(x, tail):
    vol = subprocess.run(['mountvol', 'D:', '/L'], capture_output=True, text=True).stdout.strip()          # reads the name of D:
    r = subprocess.run('mklink /J "%s" "%s"' % (x.base / 'w/one/deep/L', vol + str(x.out)[3:] + tail), shell=True, capture_output=True, text=True, errors='replace')
    if r.returncode:
        raise OSError('mklink: ' + (r.stderr or r.stdout).strip())


at = lambda x, n='L': x.base / 'w/one/deep' / n
UP = r'..\..\..\..\outside'
LINKS = {
    'junction out': lambda x: J(x.out, at(x)),
    'junction out, capitals': lambda x: J(str(x.out).upper(), at(x)),
    'junction by volume name': lambda x: mklink_volume(x, ''),
    'junction by volume name, aim not there': lambda x: mklink_volume(x, '\\nothing'),
    'junction to a neighbour named like BASE': lambda x: (os.mkdir(str(x.base) + '_2'), J(str(x.base) + '_2', at(x))),
    'symlink to file': lambda x: sym(x.out / 'precious.txt', at(x)),
    'symlink to file, relative': lambda x: sym(UP + r'\precious.txt', at(x)),
    'symlink to folder': lambda x: sym(x.out, at(x), True),
    'symlink to folder, relative': lambda x: sym(UP, at(x), True),
    'symlink, aim not there': lambda x: sym(x.out / 'nothing', at(x)),
    'symlink from the root of the drive': lambda x: sym(str(x.out)[2:], at(x), True),
    'chain junction, junction out': lambda x: (J(x.out, x.base / 'stays/J'), J(x.base / 'stays/J', at(x))),
    'chain, below the first link': lambda x: (J(x.out, x.base / 'stays/J'), J(x.base / 'stays/J/sub', at(x))),
    'chain, below the first link, aim not there': lambda x: (J(x.out, x.base / 'stays/J'), J(x.base / 'stays/J/not_there', at(x))),
    'chain out and back in': lambda x: (J(x.base / 'stays', x.out / 'back'), J(x.out / 'back', x.base / 'stays/J'), J(x.base / 'stays/J', at(x))),
    'link whose name ends with a point': lambda x: J(x.out, L(at(x, 'dot.'))),
    'link in a folder whose name ends with a space': lambda x: (os.mkdir(L(at(x, 'fold '))), J(x.out, L(at(x, 'fold ')) + '\\L')),
}


def part1():
    print('PART 1: links that lead out, in an entry; check() only. Expected: STOPS')
    for i, (name, make) in enumerate(LINKS.items()):
        x = World('link_%02d' % i)
        try:
            make(x)
        except OSError as e:
            print('  not made here |', name, '|', own(e)); continue
        x.count()
        r, why = x.check()
        print('  %s | %s | %s' % (r, name, why))
        if r == 'PASSES':
            for e in os.scandir(L(at(x, '').__str__().rstrip('\\'))):
                if os.path.islink(e.path) or os.path.isjunction(e.path):
                    print('      text of the link:', own(os.readlink(e.path)), '| leads():', [own(z) for z in x.m.leads(e.path)])


# ---------- 2  second names ----------
def part2():
    print('PART 2: a second name outside of the list; the removal is only recorded')
    x = World('names_single_file')
    put(x.base / 'big.dat', b'0' * 100)
    os.link(x.base / 'big.dat', x.out / 'second_name.dat')
    os.chmod(x.out / 'second_name.dat', stat.S_IREAD)                  # my own made-up file
    x.paths.append(str(x.base / 'big.dat')); x.count()
    print('  entry that is a single file with a second name outside, read-only:', x.check()[0])
    log = dict(files=0, folders=0, links=0, left=[], stopped=None)
    x.m.remove(x.paths[-1], log)
    print('     calls recorded:', [(c[0], own(c[1])) for c in x.calls], '| names of the file:', os.lstat(x.base / 'big.dat').st_nlink)
    x = World('names_in_folder')
    os.link(x.base / 'w/one/a.txt', x.out / 'second_name.txt'); x.count()
    print('  the same inside of a folder entry:', *x.check())
    x = World('names_after_check'); x.count(); r = x.check()[0]
    os.link(x.base / 'w/one/a.txt', x.out / 'second_name.txt'); os.chmod(x.out / 'second_name.txt', stat.S_IREAD)
    x.m.remove(x.paths[0], log)
    print('  second name made after the check (%s):' % r, [(c[0], own(c[1])) for c in x.calls if c[1].endswith('a.txt')])


# ---------- 3  a folder replaced by a link between the look and the removal ----------
def part3():
    print('PART 3: replaced between look and removal; the removal is only recorded. Expected: no call that lands outside of BASE')
    log = lambda: dict(files=0, folders=0, links=0, left=[], stopped=None)

    # a  the entry's own folder is moved away and a junction to its new place is left, while its first child is being removed
    x = World('moved_while_running'); x.count(); r = x.check()[0]
    kind, seen = x.m.kind, []

    def moved(p):
        k = kind(p)
        if p.endswith('a.txt') and not seen:
            seen.append(1)
            os.rename(x.base / 'w/one', x.out / 'one_moved'); J(x.out / 'one_moved', x.base / 'w/one')
        return k
    x.m.kind = moved
    lg = log()
    try:
        x.m.written(x.paths[0]); x.m.remove(x.paths[0], lg); end = 'no stop'
    except (x.m.Stop, OSError) as e:
        end = 'stop: ' + own(e)
    print('  a  check', r, '| end:', end, '| counted', lg)
    for c in x.outside(): print('       lands outside:', c[0], own(c[1]), '->', own(c[2]).replace('\\\\?\\', ''))

    # b  a folder below becomes a junction right between kind() and scandir()
    x = World('swapped_before_scandir'); x.count(); r = x.check()[0]
    kind2, seen2 = x.m.kind, []

    def swapped(p):
        k = kind2(p)
        if p.endswith('deep') and not seen2:
            seen2.append(1)
            os.rename(x.base / 'w/one/deep', x.base / 'stays/deep_moved'); J(x.out, x.base / 'w/one/deep')
        return k
    x.m.kind = swapped
    lg = log()
    try:
        x.m.remove(x.paths[0], lg); end = 'no stop'
    except (x.m.Stop, OSError) as e:
        end = 'stop: ' + own(e)
    print('  b  check', r, '| end:', end, '| counted', lg)
    for c in x.outside(): print('       lands outside:', c[0], own(c[1]), '->', own(c[2]).replace('\\\\?\\', ''))

    # c  a folder below becomes a junction before remove() comes to it
    x = World('swapped_earlier'); x.count(); r = x.check()[0]
    os.rename(x.base / 'w/one/deep', x.base / 'stays/deep_moved'); J(x.out, x.base / 'w/one/deep')
    try:
        x.m.remove(x.paths[0], log()); end = 'no stop'
    except (x.m.Stop, OSError) as e:
        end = 'stop: ' + own(e)
    print('  c  check', r, '| end:', end, '| lands outside:', x.outside())


# ---------- 4  paths of the list ----------
def part4():
    print('PART 4: ways to write a path; check() only. Expected: STOPS, or the entry itself')
    for i, (name, f) in enumerate({
        'other letters': lambda x: str(x.base / 'W/ONE'),
        'trailing space': lambda x: str(x.base / 'w/one') + ' ',
        'stream': lambda x: str(x.base / 'w/one') + ':s',
        'long form': lambda x: L(x.base / 'w/one'),
        '..': lambda x: str(x.base) + r'\w\..\..\outside',
        'below a junction to a place inside': lambda x: (J(x.base / 'stays', x.base / 'w/three'), str(x.base / 'w/three') + '\\small.txt')[1],
    }.items()):
        x = World('path_%02d' % i)
        x.m.ENTRIES = [(f(x), 1, 1, 0, 2)]
        print('  %s | %s | %s' % (x.check()[0], name, x.check()[1]))
    x = World('point_twins')
    put(L(x.base / 'w') [4:] + '\\one.\\twin.txt'); x.count()
    print('  folder "one" in the list and folder "one." beside it:', x.check()[0])
    lg = dict(files=0, folders=0, links=0, left=[], stopped=None); x.m.remove(x.paths[0], lg)
    print('     calls in "one.":', [c[1] for c in x.calls if '\\one.\\' in c[1] or c[1].endswith('one.')], '| all calls:', [(c[0], own(c[1])) for c in x.calls])


for part in (part1, part2, part3, part4):
    part()
print('nothing was deleted; removals recorded only')
