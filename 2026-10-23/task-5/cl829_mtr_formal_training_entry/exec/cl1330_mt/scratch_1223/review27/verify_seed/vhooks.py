"""hooks41 first, then faults of mine: args.mine = [...]
 cert_rows:n     the first n calls of staged_r11.certificate_rows raise MemoryError (the only statement I found behind the F records and outside a try)
 lists:n         from the time a stage_failed was answered, the first n folder listings through seed41.sealed raise OSError
 state_dies:n    the process is gone when the n-th STATE would be written"""
import importlib.util
import os
import sys
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    main = sys.modules['__main__']
    for f in a['mine']:
        name, n = f.split(':')[0], [int(f.split(':')[1])]
        if name == 'cert_rows':
            import staged_r11
            right = staged_r11.certificate_rows

            def rows(x, right=right, n=n):
                if n[0]:
                    n[0] -= 1
                    raise MemoryError('made-up')
                return right(x)
            staged_r11.certificate_rows = rows
        if name == 'lists':
            sealed = main.sealed

            def lists(folders, sealed=sealed, n=n):
                if n[0]:
                    n[0] -= 1
                    raise OSError(5, 'made-up')
                return sealed(folders)
            main.sealed = lists
        if name == 'state_dies' and sys.argv[4:] != ['close']:
            import common41
            whole = common41.whole

            def write(path, data, whole=whole, n=n):
                if Path(path).name.startswith('STATE'):
                    n[0] -= 1
                    if not n[0]:
                        os._exit(9)
                return whole(path, data)
            common41.whole = write
    return out
