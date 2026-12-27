"""Label files through the reader of the real read; one scene file raises EIO in os.open or in read, a given number of times."""
import errno, importlib.util, io, os, sys
from pathlib import Path
def files(doc, step):
    import ledger41
    a = doc['rehearsal']['args']
    reh = Path(a['reh'])
    sys.path.insert(0, str(reh))
    spec = importlib.util.spec_from_file_location('dress42', reh / 'dress42.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    g = m.Generated(**a['generated'])
    disk, made, root = ledger41.Files(), g.get, Path(doc['labels']['converted_root'])
    note = Path(a['note'])
    left = [a['times'] if step == 'seed_20261006' else 0]
    real_open = os.open
    class OS:
        def __getattr__(self, k): return getattr(os, k)
        def open(self, path, flags, *more, **kw):
            if str(path) == a['where'] and left[0]:
                left[0] -= 1
                raise OSError(errno.EIO, 'made-up')
            return real_open(path, flags, *more, **kw)
    ledger41.os = OS()
    def get(path, pin):
        if Path(path).is_relative_to(root) or str(path) == doc['labels']['annotations']['path']:
            with note.open('a') as f: f.write('%s %s\n' % (step, Path(path).name))
            return disk.get(path, pin)
        return made(path, pin)
    g.get = get
    return g
