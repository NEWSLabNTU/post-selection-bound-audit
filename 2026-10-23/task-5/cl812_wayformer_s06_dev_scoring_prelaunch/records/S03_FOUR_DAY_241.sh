nvidia-smi -L
set -eu
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'CL812'
B = {'files': {'windows': ['/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz', 'b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28'], 'matched': ['/home/thsxw/cl131/cl149_gate/development_v2_matched_recordings.csv', 'fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d'], 'scene_manifest': ['/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json', '31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75'], 'scorer': ['/home/thsxw/cl131/cl149_gate/ego_scorer.py', '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'], 'references': ['/home/thsxw/cl131/cl149_gate/reference_predictors.py', 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'], 'eligibility': ['/home/thsxw/cl131/cl149_gate/eligibility_v1_0_1.py', '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'], 'cl149': ['/home/thsxw/cl131/cl149_gate/cl149_gate.py', '3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8']}, 'scene_root': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios', 'formal_sha256': '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95', 'formal_windows': 2915, 'python': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', 'cl131_code': '/home/thsxw/cl131/formal_s20261007/code', 'a1': 'e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35'}
PAIRS = [('2021.05.13.17.53.42_veh-35', 1620928605001142, '2021.05.13_veh-35'), ('2021.05.13.17.53.42_veh-35', 1620928860001106, '2021.05.13_veh-35'), ('2021.05.13.17.53.42_veh-35', 1620929130000999, '2021.05.13_veh-35'), ('2021.05.13.17.53.42_veh-35', 1620929475000770, '2021.05.13_veh-35')]

import csv, gzip, hashlib, json, sys
from pathlib import Path
from datetime import datetime
print("TIME", datetime.now().astimezone().isoformat(), flush=True)
for role in ("scorer", "references", "matched", "windows"):
    path, expected = B["files"][role]
    observed = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    print(role, "expected", expected, "observed", observed, flush=True)
    assert observed == expected
sys.path.insert(0, str(Path(B["files"]["scorer"][0]).parent))
import ego_scorer as es
assert Path(es.__file__).resolve() == Path(B["files"]["scorer"][0]).resolve()
with open(B["files"]["matched"][0], encoding="utf-8-sig", newline="") as f:
    matched = {r["recording_id"]:r["vehicle_day"] for r in csv.DictReader(f)}
with gzip.open(B["files"]["windows"][0], "rt", encoding="utf-8-sig", newline="") as f:
    registry = {(r["recording_id"], int(r["actual_anchor_timestamp_us"])): r["vehicle_day"] for r in csv.DictReader(f)}
actual = []
for rec, anchor, day in PAIRS:
    assert day == registry[rec, anchor]
    actual.append(day)
    print("WINDOW", rec, anchor, day, "on_registered_matched", rec in matched)
n = len(set(actual))
print("REPLAY_INPUT synthetic minus-one mm per distinct day; no labels or trajectories", n)
for count in (n, 2):
    result = es.minimum_usability_gate([-1.] * count, [-1.] * count)
    print("BOOTSTRAP", count, json.dumps(result, sort_keys=True), flush=True)

CL812
