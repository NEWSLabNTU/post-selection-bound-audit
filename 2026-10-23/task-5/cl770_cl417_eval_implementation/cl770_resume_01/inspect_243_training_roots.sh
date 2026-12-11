nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'ROOTS'
from pathlib import Path
import hashlib
import json

base = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
p1 = Path('/mnt/disk1/thsxw/cl417_exposure/p1')
for path in (p1 / 'T8_ROOTS_V3.json', base / 'code/task_CL107_formal_v3/frozen/frozen_roots.json',
             p1 / 'train_pool_v2_recordings.csv'):
    if not path.is_file():
        print('ABSENT', path, flush=True)
        continue
    raw = path.read_bytes()
    print('SOURCE', path, len(raw), hashlib.sha256(raw).hexdigest(), flush=True)
    if path.suffix == '.json':
        data = json.loads(raw)
        print('ROOT_CONTAINER_KEYS', sorted(data) if isinstance(data, dict) else type(data).__name__, flush=True)
        roots = data.get('roots', []) if isinstance(data, dict) else data
        roots = list(roots.values()) if isinstance(roots, dict) else roots
        if roots:
            first = roots[0]
            print('ROOT_ENTRY_KEYS', sorted(first), flush=True)
            print('ROOT_FIRST_PATHS', {k: v for k, v in first.items() if k in ('root_id', 'path', 'h5_dir', 'h5_name', 'artifact_sha256')}, flush=True)
manifest = base / 'code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json'
raw = manifest.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d'
entry = json.loads(raw)['scenes'][0]
scene = Path(entry['path'])
print('TRAIN_SCENE_PATH', scene, scene.is_file(), flush=True)
ROOTS
