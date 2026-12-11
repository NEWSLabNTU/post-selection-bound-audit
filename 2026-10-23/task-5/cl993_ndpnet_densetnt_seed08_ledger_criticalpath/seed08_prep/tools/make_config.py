"""Write the NDPNet 08 waiter config from the 118 reading, cross-checked against the independent on-file sources.

Usage: python -B make_config.py <read118 record> <runner file> <out config> [--poll S] [--rehearsal-digests <json>]
Digests of the bound 118 files come from the read118 record (sha256 computed on 118). Each is asserted equal to its
independent source: launch_118_r2.sh lines 21, 23, 24 (train_seed.py, train_womd.py, full_build_receipt.json) and
seed_windows_118.txt line 73 (order_20261008.jsonl). womd_data.py has no earlier binding; its 118 digest is recorded.
The runner's digest is computed here from the local file. --rehearsal-digests replaces the 118 digests by stand-in
ones (rehearsal only; the cross-check is then skipped and the config says so). Refuses to overwrite.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
NDP = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/ndpnet/formal'
R = '/home/thsxw/ndpnet_womd_prep_20261202'
C = '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final'
ap = argparse.ArgumentParser()
ap.add_argument('record')
ap.add_argument('runner')
ap.add_argument('out')
ap.add_argument('--poll', type=float, default=60)
ap.add_argument('--rehearsal-digests')
a = ap.parse_args()
paths = [f'{R}/two_seed_launcher/train_seed.py', f'{R}/ndpnet/formal/train_womd.py', f'{R}/ndpnet/formal/womd_data.py',
         f'{R}/full_build_receipt.json', f'{C}/order_20261008.jsonl']
if a.rehearsal_digests:
    dig = json.loads(Path(a.rehearsal_digests).read_text())
    note = 'REHEARSAL: stand-in digests'
else:
    text = Path(a.record).read_text(encoding='utf-8')
    j = json.loads(next(x for x in text.splitlines() if x.startswith('READ118 '))[len('READ118 '):])
    dig = {p: j['sha256'][p][0] for p in paths}
    launch = (NDP / 'launch/launch_118_r2.sh').read_text(encoding='utf-8').splitlines()
    windows = (NDP / 'records/seed_windows_118.txt').read_text(encoding='utf-8', errors='replace').splitlines()
    src = {paths[0]: launch[20].split()[0], paths[1]: launch[22].split()[0], paths[3]: launch[23].split()[0],
           paths[4]: windows[72].split()[0]}
    for p, d in src.items():
        assert re.fullmatch(r'[0-9a-f]{64}', d) and dig[p] == d, (p, dig[p], d)
        print('cross-checked', p, d)
    note = 'from the read118 record, cross-checked'
runner = Path(a.runner)
cfg = dict(gpu='GPU-911e7491-9515-5b40-860a-2a3e24c60be8', poll_seconds=a.poll, note=note,
           sha256={**{p: dig[p] for p in paths}, f'{R}/seed08_launcher/run_seed08.sh': hashlib.sha256(runner.read_bytes()).hexdigest()})
with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
    json.dump(cfg, f, indent=1, sort_keys=True)
    f.write('\n')
print(json.dumps(cfg, indent=1))
print('config sha256', hashlib.sha256(Path(a.out).read_bytes()).hexdigest())
