"""Read only an artificial view twice to diagnose the first fixture reference."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autobot_c436_next as ab

raw = json.dumps(dict(purpose=ab.VIEW_PURPOSE, cell='AutoBot', name='F0',
                      columns=[['feature-' + str(i), '1'] for i in range(20)],
                      rows=[['fabricated-window', 'fabricated-anchor']])).encode()
first = ab.independent_view(raw, ab.sha(raw))
second = ab.independent_view(raw, ab.sha(raw))
print('same_reviewed_bytes_equal_view_fields', first == second)
print('separate_parse_same_python_object', first is second)
