"""Build the CL65 r2 config from the CL62 stage-1 config: same inputs/limits/gates, new product/control/code
paths and task id, v2 code SHAs, and the retained run-1 product binding.  Local only."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
R2 = HERE.parents[1]
CL = R2.parent
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
CODE_DIR = P + '/code/task_CL65_h5_batch0006_r2'
RET = P + '/data/h5/train-s02-batch-0006-autobot-full'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


base_raw = (CL / 'stage1/evidence/config/stage1_config.json').read_bytes()
assert hashlib.sha256(base_raw).hexdigest() == 'd8d7f932ea405e19a4420b612213bd2441227268f558a624481f7b68bc2bb2a3'
cfg = json.loads(base_raw)
final = {}
for line in (CL / 'stage1/evidence/final/stdout.jsonl').read_text(encoding='utf-8').splitlines():
    row = json.loads(line)
    final.setdefault(row['kind'], []).append(row)
product = next(L for L in final['listing'] if L['label'] == 'product')
prov_sha = next(e['sha256'] for e in product['entries'] if e['rel'] == 'provenance.jsonl')
gate = json.loads((CL / 'stage1/evidence/final/files/product/gate_report.json').read_text(encoding='utf-8'))
assert gate['h5']['path'] == RET + '/0.h5'

sources = {'supervisor.py': R2 / 'code/supervisor.py', 'verify_full_h5.py': R2 / 'code/verify_full_h5.py',
           'stage1_driver.py': R2 / 'code/stage1_driver.py'}
for name in ('d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py'):
    sources[name] = CL / 'stage0/code' / name
code_sha = {n: sha(p) for n, p in sources.items()}
for n in ('d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py'):
    assert code_sha[n] == cfg['code_sha256'][n], 'unchanged file differs: ' + n

cfg.update({
    'schema': 'cl65-stage1-r2-config-v1',
    'task_id': 'cl65-train-s02-batch-0006-autobot-full-r2', 'component': 'cl65_full_autobot_h5',
    'output_root': P + '/data/h5/train-s02-batch-0006-autobot-full-r2',
    'control_dir': P + '/runtime/task_CL65_h5_batch0006_r2',
    'code_dir': CODE_DIR, 'code_sha256': code_sha,
    'provenance_base_dataset': {'path': CODE_DIR + '/base_dataset_provenance.py', 'sha256': code_sha['base_dataset_provenance.py']},
    'retained': {'h5': {'path': RET + '/0.h5', 'sha256': gate['h5']['sha256']},
                 'provenance': {'path': RET + '/provenance.jsonl', 'sha256': prov_sha}},
    'base_config_sha256': hashlib.sha256(base_raw).hexdigest(),
})
raw = json.dumps(cfg, sort_keys=True, indent=1).encode('utf-8')
(HERE / 'stage1r2_config.json').write_bytes(raw)
print('stage1r2_config.json', hashlib.sha256(raw).hexdigest())
print(json.dumps(cfg['retained']))
for n, d in sorted(code_sha.items()):
    print(d, n)
