nvidia-smi || exit $?
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 ionice -c 3 nice -n 19 /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -I -B - <<'MASK_CENSUS'
import collections
import hashlib
import json
import re
import struct
import time
from pathlib import Path

from scenarionet.converter.waymo.waymo_protos import scenario_pb2

started = time.monotonic()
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

membership = Path('/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl')
digest = hashlib.sha256()
groups = collections.defaultdict(lambda: collections.defaultdict(set))
physical = set()
reference_duplicates = 0
reference_rows = 0
with membership.open('rb') as source:
    for line in source:
        digest.update(line)
        row = json.loads(line)
        scenario = row['scenario_id']
        track = row['center_objects_id']
        if (scenario, track) in physical:
            reference_duplicates += 1
        physical.add((scenario, track))
        groups[row['root_id']][scenario].add(track)
        reference_rows += 1
if digest.hexdigest() != '8312a6bd8bde59ea38fe1e0af7347cd0135e23fbe2dba45e08d7c5323300d49d':
    raise ValueError('Physical training membership mismatch')
if set(groups) != {'training-' + shard for shard in files}:
    raise ValueError('Reference and raw inventory use different shards')
del physical

totals = collections.Counter()
patterns_total = collections.Counter()
for shard, path in sorted(files.items()):
    members = groups['training-' + shard]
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

print('TOTAL', json.dumps(dict(shards=len(files), reference_rows=reference_rows,
    reference_duplicates=reference_duplicates, counts=totals, patterns=patterns_total,
    elapsed_seconds=time.monotonic()-started), sort_keys=True), flush=True)
MASK_CENSUS
