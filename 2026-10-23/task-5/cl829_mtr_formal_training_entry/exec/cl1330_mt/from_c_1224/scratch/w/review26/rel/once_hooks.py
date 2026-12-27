"""The made-up set of dress42, and one passing I/O error of the system at the opening of one converted scene, after the access record, once.
args: generated, breaks = {"<step>": [path of the scene file, how often]}"""
import errno, importlib.util, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
def files(doc, step):
    import ledger41
    a = doc['rehearsal']['args']
    sys.path.insert(0, str(HERE / 'copy/rehearsal'))
    spec = importlib.util.spec_from_file_location('dress42', HERE / 'copy/rehearsal/dress42.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    if step in a['breaks']:
        where, left = a['breaks'][step]
        left, right = [left], os.open
        def once(path, flags, *more, **kw):
            if str(path) == where and left[0]:
                left[0] -= 1
                raise OSError(errno.EIO, 'made-up')
            return right(path, flags, *more, **kw)
        ledger41.os = type('os', (), {k: getattr(os, k) for k in dir(os)})()
        ledger41.os.open = once
    g = m.Generated(**a['generated'])
    disk, made, labels = ledger41.Files(), g.get, Path(doc['labels']['converted_root'])      # the label files through the reader of the real read
    g.get = lambda path, pin: disk.get(path, pin) if Path(path).is_relative_to(labels) else made(path, pin)
    return g
