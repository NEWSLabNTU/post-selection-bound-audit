"""Recompute window 0002 of the toy formal ledger the way make does (E.run_window) and compare field by field with the stored shard. usage: why_f1.py TOY LABEL"""
import json, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / 'tools'))
import toy_cause as Y
import torch
root = Path(sys.argv[1]).resolve()
Y.T.load(root, H.parent / 'tools')
import entry_tp as E, compare_ledgers as C
torch.set_num_threads(4)
ad = Y.adapter(E, 20261007, 'plain')
m = json.loads((root / 'inputs/toy-window-0002/INPUT.json').read_text())['windows'][0]
with np.load(root / 'inputs/toy-window-0002/history.npz') as z:
    a = {k: z[k] for k in z.files}
o, _ = E.run_window(ad, m['meta'], a, 128)
row = [json.loads(x) for x in (root / 'ledgers/prod_formal_s07/LEDGER.jsonl').read_text().splitlines()][2]
s = C.shard(root / 'ledgers/prod_formal_s07', row)[0]
for k in ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1'):
    bad = np.flatnonzero((o[k] != s[k]).reshape(len(o[k]), -1).any(1))
    d = np.abs(o[k].astype(float) - s[k].astype(float)).max()
    print(sys.argv[2], k, 'rows differing', len(bad), bad[:14].tolist(), 'largest', d)
print(sys.argv[2], 'threads', torch.get_num_threads(), torch.__version__)
