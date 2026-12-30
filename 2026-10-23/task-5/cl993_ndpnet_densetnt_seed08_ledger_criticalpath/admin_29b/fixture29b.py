"""PC only. No path from the request is resolved on this machine."""
import ast
import hashlib
import stat
from pathlib import Path
from types import SimpleNamespace as NS


def check(name, got, want):
    print(name, 'observed='+str(got), 'expected='+str(want), flush=True)
    if got != want:
        raise AssertionError(name)


raw = Path(__file__).with_name('REQUEST_118_29B_01.sh').read_bytes()
check('fixed-bytes', hashlib.sha256(raw).hexdigest(), '874ae0802bbaf9bf883917dab6ec66f95fae21a5eb71fd3d839582b1c0a2039c')
lines = raw.decode('ascii').splitlines()
check('envelope', lines[:3] == ['nvidia-smi --help >/dev/null 2>&1 || exit 71', 'set -eu',
     "exec /usr/bin/python3 -IBS - 2>/dev/null <<'DENSE29B'"] and lines[-1] == 'DENSE29B'
     and lines.count('DENSE29B') == 1 and b'\r' not in raw, True)
tree = ast.parse('\n'.join(lines[3:-1]))
check('imports', [a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names],
      ['os', 'stat', 'sys'])
check('entry', ast.unparse(tree.body[-1].test), "__name__ == '__main__'")
check('io', sorted(set(n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call)
      and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
      and n.func.value.id == 'fs')), ['close','fstat','geteuid','getuid','open','read','stat'])
# Execute the exact embedded definitions only. The terminal entry is false and the only fs is a fake.
env = {'__name__': 'synthetic_request'}
exec(compile(tree, '<request-definitions>', 'exec'), env)
check('separate',env['CHOICE'] != env['ZERO'],True)
check('fixed-parent',env['CHOICE'].rsplit('/',2)[0] == env['ZERO'].rsplit('/',2)[0],True)
check('leaves', [env[k].split('/')[-1] for k in ('CHOICE','ZERO')], ['BASELINE','FINISHED_36'])


class Fake:
    O_RDONLY, O_DIRECTORY, O_NOFOLLOW, O_CLOEXEC, O_NONBLOCK = 0,2,4,8,16
    def __init__(self, change):
        self.change = change
        self.raw = {'alt': b'reader133\n','word': b'unknown\n','oversize':b'main118\nX'}.get(change,b'main118\n')
        self.seen = set()
        self.fds = {}
        self.edges = {}
        self.info = {}
        self.reads = 0
        self.calls = []
        for k in ('CHOICE', 'ZERO'):
            here = '/'
            for part in env[k].split('/')[1:]:
                full = here.rstrip('/') + '/' + part
                self.edges[here,part] = full
                here = full
        for i,key in enumerate(['/']+list(self.edges.values())):
            folder = key not in (env['CHOICE'],env['ZERO'])
            self.info[key] = dict(st_mode=stat.S_IFDIR if folder else stat.S_IFREG, st_uid=43, st_ino=i,
                st_dev=17,st_nlink=1,st_size=len(self.raw) if key==env['CHOICE'] else 25,st_mtime_ns=5,st_ctime_ns=1)
        field = {'link':'st_mode','hard':'st_nlink','user':'st_uid','fifo':'st_mode'}
        if change in field:
            self.info[env['CHOICE']][field[change]] = dict(link=stat.S_IFLNK,hard=2,user=90,fifo=stat.S_IFIFO)[change]
        if change == 'parent-link':
            self.info[env['CHOICE'].rsplit('/',1)[0]]['st_mode'] = stat.S_IFLNK
        if change == 'mark-link':
            self.info[env['ZERO']]['st_mode'] = stat.S_IFLNK
        if change == 'empty':
            self.info[env['ZERO']]['st_size'] = 0

    def getuid(self): return 43
    def geteuid(self): return 43
    def open(self,name,flags,*,dir_fd=None):
        target = '/' if dir_fd is None and name == '/' else self.edges[self.fds[dir_fd],name]
        if target == env['ZERO'] or flags != (28 if target == env['CHOICE'] else 14):
            self.calls.append('denied')
        self.calls.append('choice' if target == env['CHOICE'] else 'directory')
        i = len(self.calls)+10
        self.fds[i] = target
        return i
    def stat(self,name,*,dir_fd,follow_symlinks):
        if follow_symlinks is not False:
            self.calls.append('denied')
        target = self.edges[self.fds[dir_fd],name]
        if self.change == 'no-mark' and target == env['ZERO']:
            raise FileNotFoundError()
        if self.change == 'no-choice' and target == env['CHOICE']:
            raise FileNotFoundError()
        if self.change == 'no-root' and target == env['ZERO'].rsplit('/',1)[0]:
            raise FileNotFoundError()
        z=NS(**self.info[target])
        if target in self.seen and self.change=='replaced' and target==env['CHOICE']:
            z.st_ino += 1
        if target in self.seen and self.change=='moved' and target==env['ZERO'].rsplit('/',1)[0]:
            z.st_ino += 1
        self.seen.add(target)
        return z
    def fstat(self,fd):
        target = self.fds[fd]
        z = NS(**self.info[target])
        if self.change=='fd' and target==env['CHOICE']:
            z.st_ino += 1
        if self.change=='changed' and target==env['CHOICE'] and self.reads:
            z.st_mtime_ns += 1
        return z
    def read(self,fd,n):
        self.reads += 1
        if self.fds[fd]!=env['CHOICE'] or n != 11:
            self.calls.append('denied')
        return self.raw[:-1] if self.change=='short' else self.raw
    def close(self,fd):
        self.fds.pop(fd)


good='W09 BASELINE=main118 ZERO_MARK=PRESENT'
for variant,rc,message,reads in [
    ('ok',0,good,1),('alt',0,'W09 BASELINE=reader133 ZERO_MARK=PRESENT',1),
    ('no-choice',3,'W09 BASELINE=MISSING ZERO_MARK=PRESENT',0),
    ('no-mark',3,'W09 BASELINE=main118 ZERO_MARK=MISSING',1),
    ('no-root',3,'W09 BASELINE=main118 ZERO_MARK=ROOT_MISSING',1),
    *((x,4,'W09 UNVERIFIED',n) for x,n in [('word',1),('oversize',0),('parent-link',0),
         ('link',0),('hard',0),('user',0),('fifo',0),('mark-link',1),('empty',1),('replaced',1),
         ('fd',0),('short',1),('changed',1),('moved',1)])]:
    f=Fake(variant)
    got=env['response'](f)
    check(variant,(got[0],got[1],f.reads,'denied' in f.calls,len(f.fds)),(rc,message,reads,False,0))
print('No host, no wrapper, no real item, no claim. PC synthetic function tests only.')
