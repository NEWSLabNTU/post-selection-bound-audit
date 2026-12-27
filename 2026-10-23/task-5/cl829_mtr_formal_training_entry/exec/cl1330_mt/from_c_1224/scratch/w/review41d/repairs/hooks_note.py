"""kind memory: the first STATE write raises MemoryError. kind room: every STATE write raises OSError, HOLD can be written; one analysis stays open."""
import importlib.util, os
from pathlib import Path
def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41']); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out = m.files(doc, step)
    if step == 'seed_20261006':
        import common41
        put, hit = common41.put, []
        def held(path, data):
            if Path(path).name.startswith('STATE'):
                if a['kind'] == 'room': raise OSError(28, 'made-up')
                if not hit: hit.append(1); raise MemoryError()
            return put(path, data)
        common41.put = held
    return out
