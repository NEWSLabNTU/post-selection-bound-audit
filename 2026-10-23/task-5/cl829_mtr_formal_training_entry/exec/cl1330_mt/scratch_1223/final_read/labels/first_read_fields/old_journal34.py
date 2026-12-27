"""What a journal of the original staged.py (version 1, eight columns) must look like without its two FDE columns."""
import json

import numpy as np

from staged_r6 import wire


def without_fde(blob, formal=None):
    """formal: digest of the new F journal, which the header of a C journal names."""
    line, _, rest = blob.partition(b'\n')
    h = json.loads(line)
    assert h['version'] == 1 and [h['columns'][3], h['columns'][7]] == ['FDE', 'gain_FDE'] and len(h['columns']) == 8
    assert (h['formal'] is None) == (formal is None)
    out = [wire(dict(h, version=2, formal=formal, columns=[c for c in h['columns'] if 'FDE' not in c]))]
    while rest:
        line, _, rest = rest.partition(b'\n')
        r = json.loads(line)
        a, b = 8 * 8 * r['rows'], 8 * 2 * r['order_rows']
        out += [line + b'\n', np.delete(np.frombuffer(rest[:a], '<f8').reshape(-1, 8), [3, 7], 1).tobytes(), rest[a:a + b]]
        rest = rest[a + b:]
    return b''.join(out)
