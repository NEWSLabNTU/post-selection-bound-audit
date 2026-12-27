"""142, python -I -B. System-call evidence for W5. Reads only, apart from the made-up files of `neg_make`.
  neg_make DIR          make a small h5, the same bytes under a neutral name, a link with a neutral name, and a .pkl
  neg_open DIR          open all four the way the forward's libraries would, print what Python's audit hook saw
  read  TRACE_DIR       all opened files found in one strace -ff folder
  forward TRACE_DIR ROOT FORMAL_ROOT   the same for the forward 06, with coverage and the link to the formal run
Prints one JSON line. Names, counts and digests only."""
import collections, hashlib, json, os, re, socket, stat, sys
from pathlib import Path

CALLS = ('open', 'openat', 'openat2', 'creat', 'open_by_handle_at', 'execve', 'execveat', 'io_uring_setup')
LIST = re.compile(r'\.(pkl|pickle|h5|hdf5|hdf|he5|lzf|lmdb|mdb|tfrecord)( \(deleted\))?$', re.I)
OLD = re.compile(r'\.h5$|\.hdf5$|/native(/|$)|/cl999_heldout_build(/|$)|label|/gt[_/]|future', re.I)
LIB = ('/usr/lib/', '/usr/share/', '/lib/', '/etc/', '/home/thsxw/cl464/venv310/', '/home/thsxw/cl464/src/', '/home/thsxw/wf_train/entry/')
TEXT = re.compile(r'\.(py|pyc|so)$|\.so\.[0-9.]+$|\.pyi$|\.pth$')
MAGIC = b'\x89HDF\r\n\x1a\n'
mode, box = sys.argv[1], Path(sys.argv[2])


def raw(s):
    """strace writes C strings with octal escapes."""
    return s.encode('latin-1', 'backslashreplace').decode('unicode_escape').encode('latin-1').decode('utf-8', 'replace')


def parse(folder):
    line = re.compile(r'^(\w+)\((.*)\)\s+= (-?\d+|\?)(.*)$')
    c, other, ends, files = collections.Counter(), [], 0, sorted(folder.glob('t.*'))
    good, tried, execs, handles = {}, collections.Counter(), [], []
    for f in files:
        rows = f.read_text('utf-8', 'surrogateescape').splitlines()
        ends += bool(rows) and rows[-1].startswith('+++ ')
        for r in rows:
            if r.startswith(('+++ ', '--- ')):
                continue
            m = line.match(r)
            if not m or m.group(1) not in CALLS:
                other.append(r[:160])
                continue
            name, args, rc, tail = m.groups()
            c[name] += 1
            q = re.search(r'"((?:[^"\\]|\\.)*)"', args)
            asked = raw(q.group(1)) if q else ''
            if name.startswith('exec'):
                if rc == '0':
                    execs.append(args[:400])
            elif name in ('open_by_handle_at', 'io_uring_setup'):
                handles.append(r[:160])
            elif rc.startswith('-') or rc == '?':
                tried[asked] += 1
            else:
                real = re.match(r'<(.*)>', tail)
                good.setdefault((asked, raw(real.group(1)) if real else ''), 0)
                good[(asked, raw(real.group(1)) if real else '')] += 1
    return dict(files=len(files), ended=ends, calls=dict(c), other=other), good, tried, execs, handles


def judge(good, tried):
    """By asked name, by the kernel's resolved name, and by the first bytes of the file itself."""
    named = sorted({a + ' -> ' + r for a, r in good if LIST.search(a) or LIST.search(r)})
    refused = sorted({r for a, r in good if (OLD.search(a) or OLD.search(r)) and not (r.startswith(LIB) and TEXT.search(r))})
    hdf, gone, regular, pick = [], [], 0, []
    for r in sorted({r for a, r in good}):
        if r.startswith(('/dev/', '/proc/', '/sys/', 'anon_inode', 'pipe:', 'socket:')):
            continue
        try:
            if not stat.S_ISREG(os.stat(r).st_mode):
                continue
            with open(r, 'rb') as f:
                head = f.read(4104)
        except OSError:
            gone.append(r)
            continue
        regular += 1
        if any(head[k:k + 8] == MAGIC for k in (0, 512, 1024, 2048, 4096)):
            hdf.append(r)
        if re.match(rb'\x80[\x02-\x05]', head):
            pick.append(r)
    return dict(named_list_or_h5=named, tried_list_or_h5=sorted(a for a in tried if LIST.search(a)), refused_not_library_text=refused,
                hdf5_bytes=hdf, starts_like_pickle=pick, regular_files_read_back=regular, gone_or_unreadable=gone)


if mode == 'neg_make':
    import h5py, pickle
    box.mkdir(mode=0o700)
    with h5py.File(box / 'scene.h5', 'w') as f:
        f['x'] = [1.0, 2.0]
    (box / 'neutral.dat').write_bytes((box / 'scene.h5').read_bytes())
    os.symlink(box / 'scene.h5', box / 'neutral_link')
    (box / 'file_list.pkl').write_bytes(pickle.dumps({'a': 1}))
    print('JSON ' + json.dumps(sorted(os.listdir(box))))
    sys.exit(0)
if mode == 'neg_open':
    import threading
    import h5py, pickle
    seen = set()
    sys.addaudithook(lambda e, a: seen.add(os.path.basename(os.fsdecode(a[0]))) if e == 'open' and a and not isinstance(a[0], int) and a[0] is not None else None)

    def look(n):
        with h5py.File(box / n, 'r') as f:
            assert float(f['x'][1]) == 2.0
    look('neutral.dat')
    look('neutral_link')
    t = threading.Thread(target=look, args=('scene.h5',))
    t.start()
    t.join()
    with open(box / 'file_list.pkl', 'rb') as f:
        assert pickle.load(f) == {'a': 1}
    print('HOOK ' + json.dumps(sorted(x for x in seen if x in ('scene.h5', 'neutral.dat', 'neutral_link', 'file_list.pkl'))))
    sys.exit(0)

meta, good, tried, execs, handles = parse(box)
out = dict(host=socket.gethostname(), trace=meta, handles=handles, distinct_opened=len(good), distinct_failed=len(tried), judge=judge(good, tried))
out['trace']['other'] = meta['other'][:10] + ['%d in all' % len(meta['other'])] if meta['other'] else []
if mode == 'forward':
    root, formal = Path(sys.argv[3]), Path(sys.argv[4])
    S = 's20261006'
    out['runner_started'] = sum('phase142.py' in e and '"%s"' % S in e for e in execs)
    out['other_forwards_started'] = sum('phase142.py' in e and ('"s20261007"' in e or '"s20261008"' in e) for e in execs)
    out['programs'] = dict(collections.Counter(re.search(r'"([^"]*)"', e).group(1) for e in execs))
    asked, real = {a for a, r in good}, {r for a, r in good}
    hook = json.loads((root / ('service/ex/%s.opens.json' % S)).read_bytes())
    allnames = asked | real | set(tried)
    miss = [p for p in hook['paths'] if p.startswith('/') and p not in allnames and os.path.realpath(p) not in allnames]
    out['hook'] = dict(h5py=hook['h5py_loaded'], paths=len(hook['paths']), absolute=sum(p.startswith('/') for p in hook['paths']), not_in_trace=miss[:20], not_in_trace_count=len(miss))
    out['cache_shards'] = len({r for r in real if r.startswith(str(root / 'cache') + '/') and r.endswith('.npz')})
    out['ledger_shards'] = len({r for r in real if r.startswith(str(root / S) + '/') and '.npz' in r})
    old = json.loads((formal / ('service/ex/%s.opens.json' % S)).read_bytes())

    def plain(names, base):
        keep = set()
        for p in names:
            p = p.replace(str(base) + '/', 'ROOT/').replace(str(formal) + '/', 'ROOT/')
            if re.search(r'^ROOT/(cache|s20261006)/.*\.npz', p):
                p = re.sub(r'/[^/]*\.npz.*$', '/WINDOW.npz', p)
            keep.add(re.sub(r'^/tmp/tmp[^/]*', '/tmp/TMP', p))
        return keep
    a, b = plain(hook['paths'], root), plain(old['paths'], formal)
    out['against_formal_06'] = dict(same=len(a & b), only_here=sorted(a - b)[:20], only_formal=sorted(b - a)[:20], formal_h5py=old['h5py_loaded'])
    by = collections.Counter()
    for r in real:
        if not r.startswith(LIB):
            by[(os.path.dirname(r) if r.startswith('/') else r.split(':')[0], os.path.splitext(r)[1])] += 1
    out['outside_libraries'] = {'%s *%s' % k: v for k, v in sorted(by.items())}
    out['forward142_sha256'] = hashlib.sha256((root / 'code/forward142.py').read_bytes()).hexdigest()
print('JSON ' + json.dumps(out, sort_keys=True))
