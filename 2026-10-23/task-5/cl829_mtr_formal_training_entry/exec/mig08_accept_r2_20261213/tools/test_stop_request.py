"""Is the prepared stop request effective for the running seed-08 attempt?  Uses the entry's own entry_stop (the bound copy from 142) and the identity
read back from 142.  usage: python -B test_stop_request.py REQUEST READ_gpu0_08_RECORD"""
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / 'mtr0708_autoresume_20261212' / 'entry_bound_142'))
import entry_stop  # noqa: E402

text = Path(sys.argv[2]).read_text(encoding='utf-8')
row = next(json.loads(x) for x in text.splitlines() if x.startswith('{') and '"kind":"controlled_stop_bound"' in x)
me = {k: row[k] for k in ('run_identity', 'run_id', 'branch_id')}
state, facts = entry_stop.read_request(sys.argv[1])
print('request', state, facts.get('read_bytes'), 'bytes; problems for the running attempt:', entry_stop.judge(facts['document'], me))
for k in me:
    print('changed %s is refused:' % k, bool(entry_stop.judge(dict(facts['document'], **{k: me[k] + 'x'}), me)))
seen = []
w = entry_stop.StopWatch({'control_path': sys.argv[1]}, me, seen.append, 40)
print('stops at the end of epoch 1:', w.at_epoch_boundary(1), seen[0]['kind'], '| at epoch 40:', entry_stop.StopWatch({'control_path': sys.argv[1]}, me, seen.append, 40).at_epoch_boundary(40))
print('control path on 142:', row['control_path'])
