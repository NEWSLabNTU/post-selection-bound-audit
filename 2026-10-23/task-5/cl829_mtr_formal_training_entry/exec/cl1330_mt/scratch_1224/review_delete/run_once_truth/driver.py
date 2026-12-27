"""driver.py <world folder on D: below this folder> <argv of the script...>: loads the review copy, puts made-up constants in, runs its main."""
import importlib.util, json, sys
from pathlib import Path
w = Path(sys.argv[1]).resolve()
HERE = Path(__file__).resolve().parent
assert w.is_relative_to(HERE) and w != HERE
c = json.loads((w / 'consts.json').read_text('utf-8'))
assert all(Path(c[k]).is_relative_to(w) for k in ('BASE', 'KEPT', 'RECEIPT')) and all(Path(e[0]).is_relative_to(w) for e in c['ENTRIES'])
s = importlib.util.spec_from_file_location('d', HERE.parent / 'delete_copy.py')
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = c['BASE'], c['KEPT'], c['KEPT_SHA'], c['RECEIPT']
m.ENTRIES = [tuple(e) for e in c['ENTRIES']]
if __name__ == '__main__':
    sys.exit(m.main(sys.argv[2:]))
