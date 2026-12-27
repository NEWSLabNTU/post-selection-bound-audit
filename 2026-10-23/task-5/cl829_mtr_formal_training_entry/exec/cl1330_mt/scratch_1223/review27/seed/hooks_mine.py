"""hooks41 of the rehearsal, and on top of it (args.mine):
  after_records       in the first stage the memory runs out once behind the last record of F, outside every try of staged_r11 (certificate_rows)
  after_product       the same directly behind F_product
  list_once           listing the folder of the stage that broke off raises OSError once, after the stage given again"""
import importlib.util
import sys
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    mine = a['mine'].get(step, [])
    if not mine:
        return out
    import staged_r11
    if 'after_records' in mine:
        right, n = staged_r11.certificate_rows, []

        def rows(x):
            n.append(1)
            if len(n) == 1:
                raise MemoryError('made-up')
            return right(x)
        staged_r11.certificate_rows = rows
    if 'list_once' in mine:
        main = sys.modules['__main__']
        sealed, left = main.sealed, [1]

        def once(folders):
            if left and Path(folders[0]).name == 'stage_01':
                left.pop()
                raise OSError(5, 'made-up')
            return sealed(folders)
        main.sealed = once
    if 'die_at_state' in mine:
        import os
        import common41
        whole = common41.whole

        def write(path, data):
            if Path(path).name.startswith('STATE') and sys.argv[4:] != ['close']:
                os._exit(9)
            return whole(path, data)
        common41.whole = write
    return out
