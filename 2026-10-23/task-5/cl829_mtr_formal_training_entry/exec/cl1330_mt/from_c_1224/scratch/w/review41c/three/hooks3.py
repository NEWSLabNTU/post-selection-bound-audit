"""My faults on top of hooks41. die_in_finish:<k>: the process is gone when the k-th finish() begins."""
import importlib.util, os
def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out = m.files(doc, step)
    for f in a['mine'].get(step, []):
        if f.startswith('die_in_finish:'):
            import staged_r10
            right, left = staged_r10.finish, [int(f.split(':')[1])]
            def finish(*x, **k):
                left[0] -= 1
                if left[0] == 0:
                    os._exit(9)
                return right(*x, **k)
            staged_r10.finish = finish
    return out
