"""Counts what each step opens, by ledger. Behind hooks41 without faults."""
import atexit
import collections
import importlib.util
import json
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out, n = m.files(doc, step), collections.Counter()
    right = out.get

    def get(path, pin):
        p = Path(path)
        n[p.parent.parent.name if p.parent.name == 'w' else 'other'] += 1
        return right(path, pin)
    out.get = get
    atexit.register(lambda: open(a['count'], 'a').write(json.dumps(dict(step=step, opened=dict(n))) + '\n'))
    return out
