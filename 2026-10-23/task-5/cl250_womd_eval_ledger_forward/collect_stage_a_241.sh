#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
cd /mnt/evo/thsxw/womd_eval/formal_v1
python3 -B - <<'PY'
import hashlib
import json
from pathlib import Path

def read(name):
    return json.loads(Path(name).read_bytes())

done = read('DONE_inputs_shared')
for name, expected in done['artifacts'].items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == expected
access = Path('INPUT_PROCESS_ACCESS.jsonl').read_bytes()
evidence = dict(input_summary=read('INPUT_SUMMARY.json'), storage_policy=read('STORAGE_POLICY.json'),
                config_diff_text=Path('CONFIG_DIFF_CL250.json').read_text(encoding='utf-8'),
                input_access_text=access.decode('utf-8'), input_access_sha256=hashlib.sha256(access).hexdigest(),
                done=done, excluded_records=sum(1 for _ in Path('EXCLUDED_INPUT_WINDOWS.jsonl').open()),
                source_markers={name: hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in
                                ('DONE_conversion', 'DONE_windows', 'DONE_inputs_shared')})
print('CL250_STAGE_A '+json.dumps(evidence, ensure_ascii=True, separators=(',', ':')))
PY
