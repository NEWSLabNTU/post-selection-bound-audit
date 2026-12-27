"""Faults for my own runs. Named by a made-up release only. args: here, note, faults {step: [..]}
  full:<prefix>:<n>   the first n writes (over all processes) of a file whose name starts with prefix: created, then ENOSPC
  log:<n>             the first n lines of STORE raise ENOSPC
  root_full           from the first record after F on, everything below the run's root is full until <here>/ROOM exists
  stage:<n>           three.one raises after F was streamed, the first n times
  slow:<s>            s seconds between the check of the release and the stage
"""
import errno
import json
import os
import time
from pathlib import Path


def count(here, key):
    p = Path(here) / ('n_' + key.replace(':', '_'))
    n = int(p.read_text()) if p.exists() else 0
    p.write_text(str(n + 1))
    return n


class Full:
    def __init__(self, f):
        self.f = f

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.f.close()

    def write(self, b):
        self.f.write(bytes(b)[:3])
        raise OSError(errno.ENOSPC, 'No space left on device')

    def fileno(self):
        return self.f.fileno()

    def close(self):
        self.f.close()


class Watched:
    def __init__(self, inner, doc, note):
        self.inner, self.note = inner, Path(note)
        self.labels = {e['path'] for s in doc['labels']['seeds'].values() for e in s.values()}

    files = property(lambda self: self.inner.files)
    bytes = property(lambda self: self.inner.bytes)

    def get(self, path, pin):
        if str(path) in self.labels:
            with self.note.open('a') as f:
                f.write('%d %s %s\n' % (os.getpid(), time.time_ns(), path))
        return self.inner.get(path, pin)


def files(doc, step):
    import ledger41
    import store41
    args = doc['rehearsal']['args']
    here, faults, root = args['here'], args['faults'].get(step, []), Path(doc['root'])
    create, write, open_ = store41.create, os.write, os.open
    state, fds = dict(full=False), {}

    def below(p):
        return Path(p).is_relative_to(root)

    def new_create(path):
        name = Path(path).name
        f = create(path)
        for x in faults:
            if x.startswith('full:'):
                _, prefix, n = x.split(':')
                if name.startswith(prefix) and count(here, x) < int(n):
                    return Full(f)
            if x == 'root_full':
                if name.startswith('F_product'):
                    state['full'] = True
                if state['full'] and below(path) and not (Path(here) / 'ROOM').exists():
                    return Full(f)
        return f

    def new_open(path, *a, **k):
        fd = open_(path, *a, **k)
        fds[fd] = str(path)
        return fd

    def new_write(fd, b):
        p = fds.get(fd, '')
        if Path(p).name.startswith('STORE_'):
            for x in faults:
                if x.startswith('log:') and count(here, x) < int(x.split(':')[1]):
                    raise OSError(errno.ENOSPC, 'No space left on device')
                if x == 'root_full' and state['full'] and below(p) and not (Path(here) / 'ROOM').exists():
                    raise OSError(errno.ENOSPC, 'No space left on device')
        return write(fd, b)
    if faults:
        store41.create, os.open, os.write = new_create, new_open, new_write
        for x in faults:
            if x.startswith('stage:'):
                import staged_r10
                right = staged_r10.three.one

                def late(core, model, seed, ids, origin, cuts, table, draws, stream, *rest, right=right, x=x):
                    if count(here, x) < int(x.split(':')[1]):
                        for _ in stream:
                            pass
                        raise MemoryError('made-up')
                    return right(core, model, seed, ids, origin, cuts, table, draws, stream, *rest)
                staged_r10.three.one = late
            if x.startswith('slow:'):
                (Path(here) / 'SLOW').write_text(str(time.time_ns()))
                time.sleep(float(x.split(':')[1]))
    return Watched(ledger41.Files(), doc, args['note'])
