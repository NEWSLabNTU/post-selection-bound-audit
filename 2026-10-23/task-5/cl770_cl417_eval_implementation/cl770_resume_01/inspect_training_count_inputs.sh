nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'TRAIN_INPUTS'
import gzip
import hashlib
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone

index_rel = 'thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz'
manifest_rel = 'thsxw/unitraj_av2_v1/code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json'
index_sha = 'ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1'
manifest_sha = 'cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d'
base = Path('/home/thsxw/cl417_exposure')


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


print('TAIPEI', datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'), flush=True)
for mount in ('/mnt/disk1', '/mnt/evo'):
    for rel, want, kind in ((index_rel, index_sha, 'P1'), (manifest_rel, manifest_sha, 'MANIFEST')):
        path = Path(mount) / rel
        if not path.is_file():
            print('INPUT_ABSENT', kind, path, flush=True)
            continue
        if sha(path) != want:
            raise SystemExit(f'INPUT_SHA_MISMATCH {kind} {path}')
        print('INPUT_MATCH', kind, path, path.stat().st_size, flush=True)
        if kind == 'P1':
            with gzip.open(path, 'rt', encoding='utf-8') as stream:
                print('INDEX_SCHEMA ' + json.dumps(stream.readline().rstrip().split('\t')), flush=True)
        else:
            data = json.loads(path.read_bytes())
            if isinstance(data, dict):
                print('MANIFEST_CONTAINER ' + json.dumps({key: type(value).__name__ for key, value in data.items()
                      if key in ('scenes', 'entries', 'items', 'rows', 'schema', 'records', 'source', 'batch_id')}), flush=True)
                values = data.get('scenes', data.get('entries', data.get('items', data.get('rows', []))))
            else:
                values = data
            first = next(iter(values.values() if isinstance(values, dict) else values), {})
            if isinstance(first, dict):
                print('MANIFEST_ENTRY_SCHEMA ' + json.dumps(sorted(first)), flush=True)
                print('TRAIN_SCENE_POINTER_SCHEMA', type(first.get('path')).__name__, flush=True)
trained = base / 'my_r3/inputs/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5'
if trained.is_file():
    print('TRAIN_H5_BOUND_PATH', trained, trained.resolve(strict=True), trained.stat().st_size, flush=True)
TRAIN_INPUTS
