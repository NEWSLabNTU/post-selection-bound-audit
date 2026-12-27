"""My own faults on top of hooks41 (read only). until_flag: the endpoint table raises until <flag> exists; die_flag: the acceptance ends the process once <flag> exists."""
import importlib.util, os, subprocess, sys
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    mine = a['mine'].get(step, [])
    flag = Path(a['flag'])
    if 'until_flag' in mine:
        import endpoint40
        right = endpoint40.window

        def window(*x):
            if not flag.exists():
                raise ValueError('made-up')
            return right(*x)
        endpoint40.window = window
        run = subprocess.run

        def dies(*x, **k):
            if flag.exists():
                os._exit(9)
            return run(*x, **k)
        subprocess.run = dies
    return out
