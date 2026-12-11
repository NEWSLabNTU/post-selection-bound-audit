#!/usr/bin/env python3
"""CL680: write the build plans (smoke = first 5 scenes, A = full batch 0001 on 243) from saved files only.

Batch inputs (manifest, mapping, scenario root, scene count) come from CL447 wf_config_v4.json (b3b631b7..., the
config of the Wayformer batch-0001 PASS attempt); UniTraj source digests and the python path come from the 243 step-1
receipt #3044 (SRC / ENV_PY lines); the read config digest is computed here from code/mtr_read_config.json.
usage: python make_plans.py OUT_DIR
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
WF_CFG = T5 / 'cl447_wayformer_train_h5_build/evidence/inputs/wf_config_v4.json'
WF_CFG_SHA = 'b3b631b777baa5f71b4013b5123d6e414e4d0af1fb8966ef687f1f0409c901a0'  # CL671 claim C01
RECEIPT = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/3044_10.4.42.243/stdout.txt'
RECEIPT_SHA = '83a9732112c6412bb6fed4e5fef83da405ea5b0b646524d10ffd4b4254afe725'      # meta.json of #3044
R = '/mnt/disk1/thsxw/cl680_mtr_pilot'
BOUND_SOURCES = ('unitraj/datasets/base_dataset.py', 'unitraj/datasets/MTR_dataset.py', 'unitraj/datasets/common_utils.py',
                 'unitraj/datasets/types.py', 'unitraj/utils/visualization.py', 'unitraj/configs/method/MTR.yaml')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(argv):
    out = Path(argv[1])
    raw = WF_CFG.read_bytes()
    assert sha(raw) == WF_CFG_SHA, 'wf_config_v4 SHA'
    wf = json.loads(raw)
    b1 = next(b for b in wf['batches'] if b['batch_id'] == 'train-s02-batch-0001')
    rec = RECEIPT.read_bytes()
    assert sha(rec) == RECEIPT_SHA, 'receipt #3044 SHA'
    text = rec.decode('utf-8')
    root = wf['unitraj_root']
    src = {}
    for m in re.finditer(r'^SRC ([0-9a-f]{64})  (\S+)$', text, re.M):
        if m.group(2).startswith(root + '/'):
            src[m.group(2)[len(root) + 1:]] = m.group(1)
    py = re.search(r'^ENV_PY (\S+) Python', text, re.M).group(1)
    assert py == wf['python'], 'python differs from the Wayformer build'
    cfg_bytes = (HERE / 'mtr_read_config.json').read_bytes()
    common = {
        'batch_id': b1['batch_id'], 'python': py, 'unitraj_root': root,
        'unitraj_source_sha256': {k: src[k] for k in BOUND_SOURCES},
        'read_config': {'path': R + '/inputs/mtr_read_config.json', 'sha256': sha(cfg_bytes)},
        'scene_manifest': b1['scene_manifest'], 'dataset_mapping': b1['dataset_mapping'],
        'scenario_root': b1['scenario_root'], 'expected_scene_count': 1416,
    }
    assert len(json.loads(Path(WF_CFG).read_text(encoding='utf-8'))['batches']) == 20
    plans = {
        'plan_smoke.json': dict(common, mode='SMOKE', smoke_scene_count=5, output_root=R + '/smoke/out', work_dir=R + '/smoke/work'),
        'plan_a.json': dict(common, mode='FULL', output_root=R + '/a/out', work_dir=R + '/a/work'),
    }
    out.mkdir(exist_ok=True)
    for name, p in plans.items():
        b = (json.dumps(p, indent=1, sort_keys=True) + '\n').encode('utf-8')
        (out / name).write_bytes(b)
        print('PLAN', name, sha(b))
    print('SCENES_IN_MANIFEST_FROM_CONFIG anchors', b1['anchors'], 'targets', b1['targets'])


if __name__ == '__main__':
    main(sys.argv)
