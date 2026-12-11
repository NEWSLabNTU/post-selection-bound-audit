nvidia-smi || exit $?
if ps -u "$(id -u)" -o ni=,args= | awk '$1 == 19 && $2 == "/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python" && $3 == "-I" && $4 == "-B" && $5 == "-" {found=1} END {exit !found}'; then
    echo PREVIOUS_LOW_PRIORITY_READER_STILL_PRESENT
    exit 42
fi
echo STAGE_previous_reader_absent
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 ionice -c 2 -n 7 nice -n 5 /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -I -B - <<'MASK_CENSUS'
import collections
import hashlib
import itertools
import json
import re
import struct
import time
from pathlib import Path

started = time.monotonic()
print('STAGE_python', flush=True)
from scenarionet.converter.waymo.waymo_protos import scenario_pb2
print('STAGE_decoder', time.monotonic()-started, flush=True)
root = Path('/mnt/evo/thsxw/womd_train/raw/training')
manifest = (root / 'SHA256SUMS_RAW_TRAIN.txt').read_bytes()
if hashlib.sha256(manifest).hexdigest() != 'a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c':
    raise ValueError('Raw training inventory mismatch')
files = {}
for line in manifest.decode().splitlines():
    name = line.split(maxsplit=1)[1].lstrip('*')
    match = re.fullmatch(r'training\.tfrecord-(\d{5})-of-01000', name)
    if not match or match[1] in files:
        raise ValueError('Invalid or duplicate shard identifier')
    files[match[1]] = root / name
print('STAGE_inventory', len(files), time.monotonic()-started, flush=True)

membership = Path('/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl')
digest = hashlib.sha256()
def member_rows():
    with membership.open('rb') as source:
        for line in source:
            digest.update(line)
            row = json.loads(line)
            yield row['root_id'], row['scenario_id'], row['center_objects_id']

totals = collections.Counter()
patterns_total = collections.Counter()
previous_scenes = set()
reference_duplicates = 0
reference_rows = 0
visited = []
for root_id, rows in itertools.groupby(member_rows(), key=lambda row: row[0]):
    shard = root_id.removeprefix('training-')
    if shard not in files or (visited and shard <= visited[-1]):
        raise ValueError('Invalid or unordered reference shard')
    visited.append(shard)
    path = files[shard]
    members = collections.defaultdict(set)
    for _, scenario, track in rows:
        reference_rows += 1
        if track in members[scenario]:
            reference_duplicates += 1
        members[scenario].add(track)
    if previous_scenes.intersection(members):
        raise ValueError('A physical scenario occurs in more than one membership shard')
    previous_scenes.update(members)
    print('STAGE_shard', shard, time.monotonic()-started, flush=True)
    seen = set()
    counts = collections.Counter(reference_unique=sum(map(len, members.values())), matched=0,
                                 duplicate_raw_matches=0, valid10=0, valid20=0, full_future60=0,
                                 any_future60=0, valid50=0, valid70=0, valid80=0)
    patterns = {format(i, '03b'): 0 for i in range(8)}
    with path.open('rb') as source:
        while True:
            header = source.read(12)
            if not header:
                break
            size, _ = struct.unpack('<QI', header)
            data = source.read(size)
            if len(data) != size or len(source.read(4)) != 4:
                raise ValueError('Short training TFRecord')
            scene = scenario_pb2.Scenario.FromString(data)
            counts['scenes'] += 1
            sid = scene.scenario_id.split('|')[0]
            centers = members.get(sid)
            if not centers:
                continue
            for track in scene.tracks:
                target = str(track.id)
                if target not in centers:
                    continue
                key = sid, target
                if key in seen:
                    counts['duplicate_raw_matches'] += 1
                    continue
                seen.add(key)
                states = track.states
                counts['matched'] += 1
                counts['valid10'] += states[10].valid
                counts['valid20'] += states[20].valid
                future = [states[t].valid for t in range(21, 81)]
                counts['full_future60'] += all(future)
                counts['any_future60'] += any(future)
                bits = tuple(states[t].valid for t in (50, 70, 80))
                for t, bit in zip((50, 70, 80), bits):
                    counts['valid' + str(t)] += bit
                patterns[''.join('1' if b else '0' for b in bits)] += 1
        counts['raw_bytes'] = source.tell()
    counts['unmatched'] = counts['reference_unique'] - counts['matched']
    totals.update(counts)
    patterns_total.update(patterns)
    print('SHARD', json.dumps(dict(shard=shard, counts=counts, patterns=patterns), sort_keys=True), flush=True)

if visited != sorted(files) or digest.hexdigest() != '8312a6bd8bde59ea38fe1e0af7347cd0135e23fbe2dba45e08d7c5323300d49d':
    raise ValueError('Incomplete coverage or changed training membership')
print('TOTAL', json.dumps(dict(shards=len(files), reference_rows=reference_rows,
    reference_duplicates=reference_duplicates, counts=totals, patterns=patterns_total,
    elapsed_seconds=time.monotonic()-started), sort_keys=True), flush=True)
MASK_CENSUS
