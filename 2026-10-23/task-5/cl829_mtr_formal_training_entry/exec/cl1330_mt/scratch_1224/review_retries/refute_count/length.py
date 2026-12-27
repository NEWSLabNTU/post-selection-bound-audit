"""How long the access record of the real run will be, from the places pinned in release41 and the ledger entries in dress/FACTS_1.json: where does the end of a count line fall among blocks of 4096 bytes?"""
import json, sys
from pathlib import Path
M = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path[:0] = [str(M / 'first_read_final/code'), str(M / 'first_read_fields')]
import release41 as R
from store41 import wire
f = json.loads((M / 'first_read_final/dress/FACTS_1.json').read_bytes())
f = f if 'ledgers' in f else next(v for v in f.values() if isinstance(v, dict) and 'ledgers' in v)
labels = dict(kind='womd-converted', converted_root=R.PLACES['converted_root'], **{k: dict(path=R.PLACES[k], sha256=v) for k, v in R.FIRST_READ.items()})
for s in ('20261006', '20261007', '20261008'):
    for words in (0, 100, 300):
        rec = wire(dict(seed=int(s), attempt=1, at='2026-12-24T01:27:30+0800', run='mtr_womd_first_read_01', release='0' * 64, purpose='MTR_WOMD_FIRST_READ', labels=labels,
                        ledgers={k: f['ledgers'][s][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=dict(path='x' * 100, instruction='x' * words)))
        n = [len(wire(dict(at='2026-12-24T01:27:30+0800', seed=int(s), read_again=9, state=w))) for w in ('label files not read to the end', 'label files read')]
        print(s, 'instruction of %d bytes: record %d, with the two count lines %d' % (words, len(rec), len(rec) + sum(n)), 'lines', n)
