"""My own faults on top of hooks41 (read only). until_flag: the endpoint table raises until <flag> exists, and the acceptance ends the process once it does; die_in_finish: the process is gone
when the second finish() begins."""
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
    if 'die_in_finish' in mine:
        import staged_r10
        right_finish, left = staged_r10.finish, [2]

        def finish(*x, **k):
            left[0] -= 1
            if not left[0]:
                os._exit(9)
            return right_finish(*x, **k)
        staged_r10.finish = finish
    return out
