"""Review only: the 60 made-up windows of makeup41.py on disk, and a document shaped as the label-free release names them (labels kind none, one closed place that is a dummy folder of mine)."""
import json, sys, time
from pathlib import Path
T = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.dont_write_bytecode = True
sys.path.insert(0, str(T / 'first_read_two_kept/rehearsal'))
import makeup41
here = Path(__file__).resolve().parent
t = time.time()
parts = makeup41.build(here / 'set60')
(here / 'closed_dummy').mkdir()
doc = dict(inputs=parts['inputs'], ledgers=parts['ledgers'], counts=parts['counts'], tables={s: dict(origins='x', closed='x', files='x', fit=dict(path=v['fit']['path'])) for s, v in parts['tables'].items()},
           labels=dict(kind='none', closed=[str(here / 'closed_dummy')]))
(here / 'FREE60.json').write_text(json.dumps(doc))
print('counts', parts['counts'], '%.0f s' % (time.time() - t))
