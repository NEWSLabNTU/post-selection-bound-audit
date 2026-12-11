import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CL247 = ROOT / 'cl247_bias_audit_native_rerank'
LOG = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log'


def hashes(text):
    return {Path(path).name: sha for sha, path in re.findall(r'^([a-f0-9]{64})  (\S+)$', text, re.M)}


original = json.loads((CL247 / 'code/config_real.json').read_text(encoding='utf-8'))
prior = hashes((CL247 / 'results/real/remote_sha.txt').read_text(encoding='utf-8'))
layout = (LOG / '5566_10.4.42.241/stdout.txt').read_text(encoding='utf-8')
ledger = {seed: sha for sha, seed in re.findall(
    r'^([a-f0-9]{64})  /home/thsxw/cl131/formal_s(\d+)/ledger/LEDGER\.jsonl$', layout, re.M)}
report = (CL247 / 'REPORT_CL247.md').read_text(encoding='utf-8')
a4 = re.search(r'^\| S-PI-med \| 20261006 \| (\d+\.\d+) \|', report, re.M).group(1)
features = hashes(layout)
data = {'A4': a4, 'features': {name: features[name] for name in ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy')},
        'seeds': {seed: {'header': original['files'][f'{seed}_ledger_header'][1], 'ledger': ledger[seed],
                         'csv': prior[f'PER_WINDOW_s{seed}.csv']} for seed in ('20261006', '20261007', '20261008')}}
print(json.dumps(data, indent=2))
