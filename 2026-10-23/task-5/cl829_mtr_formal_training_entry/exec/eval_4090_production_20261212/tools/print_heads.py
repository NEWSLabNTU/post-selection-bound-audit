"""Print one HEAD line per finished ledger (job, checkpoint, device, strict) for judge_checks.py.  usage: python -B print_heads.py DIR"""
import json
import sys
from pathlib import Path
for p in sorted(Path(sys.argv[1]).glob('*/HEADER.json')):
    h = json.loads(p.read_text(encoding='utf-8'))
    print('HEAD ' + json.dumps({'job': p.parent.name, 'checkpoint_sha256': h['model'].get('checkpoint_sha256'), 'device_name': h['flags'].get('device_name'), 'strict': h['strict_determinism'],
                                'matmul': h['flags'].get('matmul_precision'), 'torch': h['model'].get('torch'), 'code': h['code'].get('ledger_4090_r2.py')}, sort_keys=True))
