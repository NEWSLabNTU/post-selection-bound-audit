"""Create a reason-first binding and the exact Phase C staging request."""

import base64
import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
RECORDS = HERE / 'records/phase_c_20261129'
TASK = '/tmp3/thsxw_cl722_mtr_trial_20261128'
PLAN_SHA = 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'
GATE = 'GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md'
GATE_SHA = '461bfe24a05f2922d3ca9024bce4e2c9f11b392efeaf704346d76e05ce1a515e'
RULING = 'RULING_CL722_PHASE_C_STEP0_UNITS_AND_R7_BASELINE.md'
RULING_SHA = 'a07afcb123af0958b7f03e56fe12f7c815d9ec76e2645e2ddaa0de7c4bc5be94'
PHASE_B_SHA = 'c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1'
BINDING = 'trial_phase_c_binding_20261129.json'
ADDENDUM = 'TRIAL_PHASE_C_RELEASE_ADDENDUM_20261129.md'
DIFF = 'trial_phase_c_diff_20261129.diff'
REASON = 'PHASE_C_REVISION_REASON_20261129.md'
ACCEPTANCE = 'ACCEPTANCE_PLAN_CL722_PHASE_C_20261129.md'
CHECK = 'check_phase_c_candidate_20261129.py'
REVISIONS = {
    'trial_segment_r5.sh': 'trial_segment_phase_c.sh', 'trial_run_r5.py': 'phase_c_run.py',
    'trial_train_r5.py': 'phase_c_train.py', 'trial_eval.py': 'phase_c_eval.py', 'timing_windows.py': 'phase_c_windows.py',
}
BOUND_BASE = {
    'trial_segment_r5.sh': 'ee8da9b369aa438dafa4a82b5940ef506eb34ae8289ec5c091bf9201fa53300e',
    'trial_run_r5.py': '9c8354e3d7264f1d240ab40ed11f123167b49b8190f9d558d6a594c0ec2e5bc8',
    'trial_train_r5.py': '4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a',
    'trial_eval.py': 'db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298',
    'timing_windows.py': '4d80efe0152e9b7ea9fa4929233b033ad795bd614fcd062dd65800c024d4b4be',
    'trial_import_route_r4.py': '8310fde5bb6c16aa2c96d73a9ae395bee7a1d769b0537e9fa0b08328160ef0b8',
    'trial_guard_r3.py': 'ce923b458c2a70f9d6ca1c9fb603fcfeaf9c27b00747318e85b047b1dff92e0e',
    'trial_guard.py': 'e77dc41c687bf796d6198cb8e5750fa6247c3ce6fc4aa7ad141a7cea3d9812a3',
    'trial_stats.py': '5556404617f00d9b655f6f4a36ff34365fcb286ad180212c6df83fd37e29ba40',
    'trial_data.py': '3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393',
    'trial_formal_config.py': 'd1fef081d65774da5231b6ca1c81337106a4fa3ea611a522aaab6d83b0f83e3c',
}


def hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def verified(name, expected):
    content = (HERE / name).read_bytes()
    if hash_bytes(content) != expected:
        raise ValueError(f'Unexpected SHA-256 for {name}')
    return content


def write(path, raw):
    with path.open('xb') as stream:
        stream.write(raw)
    print(hash_bytes(raw), path)
    return raw


def joined_diff(originals, candidates):
    blocks = []
    for original, revised in REVISIONS.items():
        old = originals[original].decode('utf-8').splitlines(keepends=True)
        new = candidates[revised].decode('utf-8').splitlines(keepends=True)
        blocks.extend(difflib.unified_diff(old, new, original, revised))
    return ''.join(blocks).encode('utf-8')


def stage(payload):
    manifest = {name: (hash_bytes(raw), base64.b64encode(raw).decode('ascii')) for name, raw in payload.items()}
    return f'''set -euo pipefail
nvidia-smi -L
cd {TASK}
date -Ins
df -B1 --output=avail,target .
umask 077
timeout 30s /usr/bin/python3 -I -S -B - <<'PY'
import base64
import hashlib
from pathlib import Path
files = {manifest!r}
for name, (digest, data) in files.items():
    target = Path(name)
    if target.exists() or target.is_symlink():
        raise SystemExit('Phase C staging target already exists: ' + name)
    if hashlib.sha256(base64.b64decode(data, validate=True)).hexdigest() != digest:
        raise SystemExit('Phase C staging payload changed: ' + name)
for name, (digest, data) in files.items():
    target = Path(name)
    with target.open('xb') as stream:
        stream.write(base64.b64decode(data, validate=True))
    observed = hashlib.sha256(target.read_bytes()).hexdigest()
    print('PHASE_C_STAGE', name, 'observed=' + observed, 'expected=' + digest)
    if observed != digest:
        raise SystemExit('Phase C staged digest differs: ' + name)
PY
date -Ins
'''.encode('ascii')


def main():
    verified('trial_input_plan_142_r3_20261128.json', PLAN_SHA)
    reason = (HERE / REASON).read_bytes()
    originals = {name: verified(name, digest) for name, digest in BOUND_BASE.items()}
    payload = {name: (HERE / name).read_bytes() for name in (*REVISIONS.values(), REASON, ACCEPTANCE)}
    for name in REVISIONS.values():
        if name.endswith('.py'):
            compile(payload[name], name, 'exec')
    gate = verified(GATE, GATE_SHA)
    ruling = verified(RULING, RULING_SHA)
    payload[GATE], payload[RULING] = gate, ruling
    delta = write(HERE / DIFF, joined_diff(originals, payload))
    payload[DIFF] = delta
    launcher = hash_bytes(payload['trial_segment_phase_c.sh'])
    addendum = f'''# CL722 Phase C release addendum

Supplement 02 and its Step 0 ruling authorize Phase C. The revised entries implement the full training passes, OOM row retention, clean R7 floors, and overlapped native single-sample evaluation. The formal guard, training input boundaries, native-step trace and launcher wall guard carry forward.

- Phase B release SHA-256 `{PHASE_B_SHA}`
- Supplement 02 SHA-256 `{GATE_SHA}`
- Step 0 ruling SHA-256 `{RULING_SHA}`
- Revised launcher SHA-256 `{launcher}`
- Retained diff SHA-256 `{hash_bytes(delta)}`
'''.encode('utf-8')
    payload[ADDENDUM] = write(HERE / ADDENDUM, addendum)
    binding = {'reason_first': {'path': REASON, 'sha256': hash_bytes(reason)},
               'release_sha256': hash_bytes(addendum), 'phase_b_release_sha256': PHASE_B_SHA,
               'local_check_sha256': hash_bytes((HERE / CHECK).read_bytes()), 'plan_sha256': PLAN_SHA,
               'files': {**BOUND_BASE, **{name: hash_bytes(value) for name, value in payload.items()}}}
    payload[BINDING] = write(HERE / BINDING, (json.dumps(binding, indent=2) + '\n').encode('utf-8'))
    write(RECORDS / 'stage_phase_c.sh', stage(payload))


if __name__ == '__main__':
    main()
