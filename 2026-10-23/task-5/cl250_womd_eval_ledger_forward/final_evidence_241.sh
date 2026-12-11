#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
cd /mnt/evo/thsxw/womd_eval/formal_v1
python3 -B - <<'PY'
import ast
import hashlib
import json
import re
import shutil
from pathlib import Path

root = Path.cwd()
stop = root/'STOP_phase_b'
complete = all((root/f'DONE_ledger_{seed}').is_file() for seed in (20261006, 20261007))
assert stop.is_file() or complete
blocked = {'ego_scorer', 'score_window', 'cl152_desc', 'cl172_analysis', 'wrap_cl168', 'wrap_cl176'}
code = {}
for path in sorted(root.glob('*.py')):
    source = path.read_text(encoding='utf-8')
    tree = ast.parse(source, filename=path.name)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert not any(set(item.name.split('.')) & blocked for item in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert not set((node.module or '').split('.')) & blocked
            assert not any(item.name in blocked for item in node.names)
        elif isinstance(node, ast.Call):
            name = getattr(node.func, 'id', getattr(node.func, 'attr', None))
            assert name not in blocked
    code[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
for path in root.glob('*.sh'):
    assert not any(re.search(r'\b'+word+r'\b', path.read_text()) for word in blocked)

manifest = root/'ARTIFACT_INVENTORY.jsonl'
items = sorted(path for path in root.rglob('*') if path.is_file() and path != manifest)
if manifest.exists():
    stored = [json.loads(row) for row in manifest.read_text().splitlines()]
    assert [row['file'] for row in stored] == [str(path.relative_to(root)) for path in items]
else:
    with manifest.open('x') as stream:
        for path in items:
            stream.write(json.dumps(dict(file=str(path.relative_to(root)), bytes=path.stat().st_size))+'\n')
result = dict(files=len(items), inventory_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),
              executable_sources_sha256=code, forbidden_calls_or_imports=0,
              available_bytes=shutil.disk_usage('/mnt/evo').free, completed=complete,
              input_access_sha256=hashlib.sha256((root/'INPUT_PROCESS_ACCESS.jsonl').read_bytes()).hexdigest())
training = Path('/home/thsxw/womd_training/cl213/restart_v2')
result['training'] = {}
for seed in (20261006, 20261007):
    name = f'womd-s{seed}-v2'
    run = training/name
    terminal = run/'job/terminal.json'
    lineage = run/'runtime'/name/'RUN_LINEAGE.jsonl'
    rows = [json.loads(row) for row in lineage.read_bytes().splitlines(keepends=True) if row.endswith(b'\n')]
    checkpoints = [row for row in rows if row.get('kind') == 'checkpoint_complete']
    proof = dict(checkpoints=len(checkpoints), last_epoch=checkpoints[-1]['epoch'] if checkpoints else None,
                 terminal_state=json.loads(terminal.read_text())['state'] if terminal.exists() else None)
    if proof['terminal_state'] == 'completed_finished':
        assert len(checkpoints) == 100 and checkpoints[-1]['epoch'] == 100
        last = checkpoints[-1]
        path = Path(last['checkpoint_path'])
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest == last['checkpoint_sha256']
        patterns = ('out of memory', 'Traceback', r'\bnan\b', r'\bkilled\b')
        counts = dict.fromkeys(patterns, 0)
        with (run/'job/console.log').open(errors='replace') as f:
            for line in f:
                for pattern in patterns:
                    counts[pattern] += len(re.findall(pattern, line, flags=re.IGNORECASE))
        proof.update(checkpoint_path=str(path), checkpoint_sha256=digest, console_counts=counts,
                     lineage_sha256=hashlib.sha256(lineage.read_bytes()).hexdigest())
    result['training'][seed] = proof
for name in ('STOP_phase_b', 'B0_READY.json', 'DONE_gate_20261006', 'DONE_gate_20261007',
             'DONE_ledger_20261006', 'DONE_ledger_20261007'):
    path = root/name
    if path.is_file():
        result[name] = json.loads(path.read_text())
print('CL250_FINAL_EVIDENCE '+json.dumps(result, ensure_ascii=True, separators=(',', ':')))
PY
