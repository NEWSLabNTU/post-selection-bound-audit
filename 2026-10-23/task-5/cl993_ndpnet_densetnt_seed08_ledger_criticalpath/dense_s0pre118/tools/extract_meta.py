"""Write rows/s0_meta_<seed>.json from the METADATA line of the 133 fetch records (values are JSON strings in the ledger)."""
import json, re
from pathlib import Path
H = Path(__file__).resolve().parents[1]
for seed in (20261006, 20261007, 20261008):
    t = (H.parent / f'dense_x118/records/s0pre_fetch133_{seed}.txt').read_text(encoding='utf-8')
    raw = json.loads(re.search(r'^METADATA (\{.*\})$', t, re.M).group(1))
    m = {k: json.loads(v) for k, v in raw.items()}
    assert t.rstrip().endswith('RESULT OK')
    (H / f'rows/s0_meta_{seed}.json').open('x').write(json.dumps(m, indent=1)); print(seed, m['seed'], m['checkpoint_sha256'][:12], m['action_table_sha256'][:12], m['comparison'])
