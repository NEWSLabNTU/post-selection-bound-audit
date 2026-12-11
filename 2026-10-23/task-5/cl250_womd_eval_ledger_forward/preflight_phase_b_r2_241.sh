#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
cd /mnt/evo/thsxw/womd_eval/formal_v1
nice -n 19 python3 -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import json, shutil, time

def digest(p):
    h=sha256()
    with p.open('rb') as stream:
        for block in iter(lambda:stream.read(4*1024*1024), b''):
            h.update(block)
    return h.hexdigest()

root=Path.cwd()
expected={'CONFIG_DIFF_CL250.json': '65884be38ac87af1aeb0666e8cb00b1fe4e6380deadd918fba6f5babeca4746e', 'INPUT_SUMMARY.json': 'd8d296a4f9be277f2e770b1f6d69db1a2cf19258087444eb2a5cb78c9fc43471', 'STORAGE_POLICY.json': '54ff7fc1bb237aba0fefdcc0e4eee415b8b116a83c7323831c4dfb75739be4c3', 'cache/WINDOWS.jsonl': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 'DONE_conversion': '25352caded694c94edde6aecf203c9ef5ec92565050d2928a2ca89d7574ae694', 'DONE_windows': 'cb0f3fdda9748fe544624e43f13aa6de7a3388118f62008592b02ffe5ff04a83', 'DONE_inputs_shared': '0b39c7c5585a449899b90c4fcaf591124ba8082b68f664a36dc51696a2c59998', 'STOP_phase_b': 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a', 'INPUT_PROCESS_ACCESS.jsonl': '598be7b7c8f9305ad8e5166bcd9bf127fd6b9c122cb1773fb24192451c229f70'}
assert not (root/'phase_b_r2').exists()
for name,want in expected.items():
    assert digest(root/name)==want, 'stage A binding differs '+name
for row in (root/'DONE_windows').read_text().splitlines():
    want,name=row.split(maxsplit=1)
    assert digest(root/name)==want,'superset artifact differs '+name
rows=[json.loads(s) for s in (root/'cache/WINDOWS.jsonl').read_text().splitlines()]
assert len(rows)==5858
for r in rows:
    for key in ('meta','npz'):
        path=root/'cache'/r[key+'_file']
        assert path.resolve().is_relative_to((root/'cache').resolve())
        assert digest(path)==r[key+'_sha256'], 'cache shard differs'
assert json.loads((root/'STORAGE_POLICY.json').read_text())['store']=='xy30'
train=Path('/home/thsxw/womd_training/cl213/restart_v2')
states={}
for seed in (20261006,20261007,20261008):
    d=train/f'womd-s{seed}-v2'
    terminal=d/'job/terminal.json'
    states[seed]=dict(launch_exists=(d/'launch.json').exists(),terminal_state=json.loads(terminal.read_text())['state'] if terminal.exists() else None)
print('CL250_R2_PREFLIGHT '+json.dumps(dict(bindings=expected,cache_shards_verified=len(rows),training=states,
    available_bytes=shutil.disk_usage('/mnt/evo').free,time=time.strftime('%Y-%m-%dT%H:%M:%S%z')),ensure_ascii=True))
PY
