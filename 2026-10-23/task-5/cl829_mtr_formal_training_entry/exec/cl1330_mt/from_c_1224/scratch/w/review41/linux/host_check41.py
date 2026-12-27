"""One look at the host before a big run: about five seconds, made-up bytes only, no release, no ledger, no label.
Usage, in the tmux shell and with the interpreter of the run: python -B -s host_check41.py <code folder> <new folder in a 0700 folder>
It uses store41 and parent41 as they are. Every line says ok or FAIL, with what was seen and what is due."""
import json, os, signal, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
code, top = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
sys.path.insert(0, str(code))
import common41 as c, parent41, store41 as s
BAD = []


def check(name, seen, due):
    BAD.extend([name] * (seen != due))
    print('%s %s: %s%s' % ('ok  ' if seen == due else 'FAIL', name, seen, '' if seen == due else '   due: %s' % (due,)), flush=True)


def word(f, *a):
    try:
        f(*a)
        return 'done'
    except s.Refused as e:
        return str(e)
    except OSError as e:
        return type(e).__name__


def site(folder):
    return NS(admin=folder / 'admin', orders=folder / 'orders', doc=dict(poll_seconds=.1))


if sys.argv[3:] == ['holder']:                           # a parent that will be killed while its child computes
    parent41.c.HERE = top
    with parent41.lock(top / 'admin/LOCK'):
        x = parent41.start(site(top), 'orphan', 'child.py', 'sleep')
        (top / 'pid.txt').write_text(str(x['p'].pid))
        time.sleep(60)
    sys.exit()

status = dict(x.split(':', 1) for x in Path('/proc/self/status').read_text().splitlines()) if Path('/proc/self/status').exists() else {}
check('signals ignored and blocked in this shell (only PIPE and XFSZ, by Python)', [status.get(k, '').strip() for k in ('SigIgn', 'SigBlk')], ['0' * 9 + '1001000', '0' * 16])
import resource
check('no limit of processor time, file size, memory', [resource.getrlimit(getattr(resource, 'RLIMIT_' + k))[0] == resource.RLIM_INFINITY for k in ('CPU', 'FSIZE', 'AS', 'DATA')], [True] * 4)
folder = s.fresh(top.resolve().parent, top.name)
for x in ('admin', 'orders'):
    s.fresh(folder, x)
s.put(folder / 'a.json', s.wire({'a': 1}))
mode = lambda p: '%o' % (os.lstat(p).st_mode & 0o7777)
check('modes of a folder and a file', [mode(folder), mode(folder / 'a.json')], ['700', '600'])
check('written and read back; the same name again', [s.read_json(folder / 'a.json'), word(s.put, folder / 'a.json', b'x')], [{'a': 1}, 'FileExistsError'])
h = s.Sink(s.fresh(folder, 'records'), lambda e: None).begin_exclusive(20261006, 'F_product')
h.write(b'abc')
check('a record sealed', [h.seal_and_verify(s.sha(b'abc')) == s.sha(b'abc'), os.listdir(folder / 'records')], [True, ['F_product']])
(folder / 'open.json').write_bytes(s.wire({'a': 1}))
os.symlink(folder / 'a.json', folder / 'link.json')
os.symlink(folder / 'records', folder / 'linked')
check('a file made without care, a link, a linked folder', [word(s.read_json, folder / 'open.json'), word(s.read_json, folder / 'link.json'), word(s.private, folder / 'linked')], ['file_rights', 'file', 'folder'])

(folder / 'child.py').write_text('''import json, os, signal, sys, time
import numpy, resource
if sys.argv[1] == 'sleep': time.sleep(30)
if sys.argv[1] == 'die': os.kill(os.getpid(), signal.SIGKILL)
print(json.dumps(dict(own_session=os.getsid(0) == os.getpid(), nice=os.nice(0), core=resource.getrlimit(resource.RLIMIT_CORE), files=sorted(map(int, os.listdir('/proc/self/fd')))[:3] + [len(os.listdir('/proc/self/fd'))],
    env=sorted(set(os.environ) - {'HOME', 'PATH'}), numpy=numpy.__version__, exe=sys.executable)))
sys.exit(3)
''')
parent41.c.HERE = folder
r = site(folder)
x = parent41.start(r, 'probe', 'child.py', 'look')
check('exit of a child through wait4', [parent41.finish(r, x), x['p'].returncode], [3, 3])
said = (folder / 'admin/probe_01.out').read_text()
import numpy
check('what the child has', json.loads(said) if said else (folder / 'admin/probe_01.err').read_text()[-500:], dict(own_session=True, nice=19, core=[0, 0], files=[0, 1, 2, 4], env=[
    'CUDA_VISIBLE_DEVICES', 'LC_ALL', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'PYTHONDONTWRITEBYTECODE', 'PYTHONUTF8'],
    numpy=numpy.__version__, exe=sys.executable))
check('a killed child', parent41.finish(r, parent41.start(r, 'killed', 'child.py', 'die')), -9)
check('an acceptance that says 3 is heard', subprocess.run([sys.executable, '-B', '-s', str(folder / 'child.py'), 'look'], capture_output=True).returncode, 3)

p = subprocess.Popen([sys.executable, '-B', '-s', __file__, str(code), str(folder), 'holder'], stdout=subprocess.DEVNULL)
while not (folder / 'pid.txt').exists() or not (folder / 'pid.txt').read_text():
    time.sleep(.05)
pid = int((folder / 'pid.txt').read_text())
taken = word(parent41.lock, folder / 'admin/LOCK')
p.kill()
p.wait()
f = parent41.lock(folder / 'admin/LOCK')                 # refused here: the child holds the lock of the dead parent
os.kill(pid, 0)
check('lock while the parent lives, and after its death with the child alive', [taken, 'free'], ['another_parent_is_running', 'free'])
os.kill(pid, signal.SIGKILL)
print('to be read by a person: host %s, uid %d, python %s, memory %.0f GB, room %.0f GB, BLAS %s, core_pattern %s' % (os.uname().nodename, os.getuid(), sys.version.split()[0],
      c.available_gb(), c.free_gb(folder), numpy.show_config(mode='dicts')['Build Dependencies']['blas']['name'], Path('/proc/sys/kernel/core_pattern').read_text().strip()))
print('all right' if not BAD else 'NOT right: ' + '; '.join(BAD))
sys.exit(bool(BAD))
